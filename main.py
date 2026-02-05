"""
Gym Plan Chatbot - FastAPI Backend
Conversation-driven chatbot that collects user data and generates personalized workout and diet plans.
"""

import uvicorn
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from planner import generate_plan, classify_goal
from diet_planner import generate_diet_plan

app = FastAPI(title="Gym Plan Chatbot")

# --- Models ---

class ChatRequest(BaseModel):
    message: str
    state: dict | None = None

class ChatResponse(BaseModel):
    reply: str
    state: dict
    plan: dict | None = None
    diet_plan: dict | None = None

class PlanRequest(BaseModel):
    user_data: dict

class RegenerateRequest(BaseModel):
    user_data: dict
    modifications: str | None = None

# --- Conversation state machine ---

STEPS = [
    "greeting", "age", "gender", "height", "weight",
    "fitness_level", "goal", "days_per_week",
    "food_preference", "meals_per_day", "calorie_target",
    "confirm", "done",
]

PROMPTS = {
    "greeting": (
        "Welcome to the Gym Plan Chatbot! 💪\n\n"
        "I'll create a personalized workout and diet plan just for you.\n"
        "Let's start — **How old are you?** (in years)"
    ),
    "age": (
        "Welcome to the Gym Plan Chatbot! 💪\n\n"
        "I'll create a personalized workout and diet plan just for you.\n"
        "Let's start — **How old are you?** (in years)"
    ),
    "gender": "Got it! **What is your gender?** (Male / Female)",
    "height": "Thanks! **What is your height?** (in cm, e.g. 175)",
    "weight": "Great! **What is your weight?** (in kg, e.g. 70)",
    "fitness_level": (
        "Nice! **What is your fitness level?**\n\n"
        "Choose one:\n"
        "• **Beginner** — New to working out or returning after a long break\n"
        "• **Intermediate** — Been training consistently for 6+ months\n"
        "• **Advanced** — Training seriously for 2+ years"
    ),
    "goal": (
        "Awesome! **What is your fitness goal?**\n\n"
        "Choose one or describe in your own words:\n"
        "• **Muscle Gain** — Build muscle and get stronger\n"
        "• **Fat Loss** — Lose fat and get lean\n"
        "• **Maintenance** — Stay fit and healthy"
    ),
    "days_per_week": "Almost there! **How many days per week can you work out?** (2-6)",
    "food_preference": (
        "Now let's plan your diet! 🍽️\n\n"
        "**What is your food preference?**\n"
        "• **Veg** — Vegetarian\n"
        "• **Non-Veg** — Non-Vegetarian (includes eggs, chicken, fish)"
    ),
    "meals_per_day": "**How many meals per day do you prefer?** (3, 4, or 5)",
    "calorie_target": (
        "**Do you have a specific daily calorie target?**\n\n"
        "Enter a number (e.g. 2000) or type **auto** to let me calculate it for you."
    ),
}


def _make_confirmation(state: dict) -> str:
    goal_display = state.get("goal", "").replace("_", " ").title()
    gender_display = state.get("gender", "").title()
    food_display = "Vegetarian" if state.get("food_preference") == "veg" else "Non-Vegetarian"
    calorie_display = state.get("calorie_target") or "Auto-calculated"
    return (
        "Here's a summary of your details:\n\n"
        f"• **Age:** {state.get('age')} years\n"
        f"• **Gender:** {gender_display}\n"
        f"• **Height:** {state.get('height')} cm\n"
        f"• **Weight:** {state.get('weight')} kg\n"
        f"• **Fitness Level:** {state.get('fitness_level', '').title()}\n"
        f"• **Goal:** {goal_display}\n"
        f"• **Days/Week:** {state.get('days_per_week')}\n"
        f"• **Diet Preference:** {food_display}\n"
        f"• **Meals/Day:** {state.get('meals_per_day')}\n"
        f"• **Calorie Target:** {calorie_display}\n\n"
        "Does this look correct? Type **yes** to generate your plan, "
        "or **no** to start over."
    )


def _validate_age(text: str) -> tuple:
    try:
        age = int(text.strip())
        if 13 <= age <= 80:
            return age, None
        return None, "Please enter a valid age between 13 and 80."
    except ValueError:
        return None, "Please enter your age as a number (e.g. 25)."


def _validate_gender(text: str) -> tuple:
    t = text.lower().strip()
    if t in ("male", "m", "man", "boy"):
        return "male", None
    elif t in ("female", "f", "woman", "girl"):
        return "female", None
    return None, "Please choose **Male** or **Female**."


def _validate_height(text: str) -> tuple:
    try:
        h = float(text.strip().replace("cm", "").strip())
        if 100 <= h <= 250:
            return h, None
        return None, "Please enter a valid height between 100 and 250 cm."
    except ValueError:
        return None, "Please enter your height as a number in cm (e.g. 175)."


def _validate_weight(text: str) -> tuple:
    try:
        w = float(text.strip().replace("kg", "").strip())
        if 30 <= w <= 300:
            return w, None
        return None, "Please enter a valid weight between 30 and 300 kg."
    except ValueError:
        return None, "Please enter your weight as a number in kg (e.g. 70)."


def _validate_fitness_level(text: str) -> tuple:
    t = text.lower().strip()
    if t in ("beginner", "intermediate", "advanced", "1", "2", "3"):
        mapping = {"1": "beginner", "2": "intermediate", "3": "advanced"}
        return mapping.get(t, t), None
    return None, "Please choose **Beginner**, **Intermediate**, or **Advanced**."


def _validate_goal(text: str) -> tuple:
    t = text.lower().strip()
    direct = {
        "muscle gain": "muscle_gain", "muscle": "muscle_gain", "gain": "muscle_gain",
        "bulk": "muscle_gain", "build muscle": "muscle_gain", "strength": "muscle_gain",
        "fat loss": "fat_loss", "lose weight": "fat_loss", "fat": "fat_loss",
        "cut": "fat_loss", "lean": "fat_loss", "weight loss": "fat_loss",
        "maintenance": "maintenance", "maintain": "maintenance",
        "stay fit": "maintenance", "general fitness": "maintenance",
    }
    if t in direct:
        return direct[t], None
    classified = classify_goal(t)
    return classified, None


def _validate_days(text: str) -> tuple:
    try:
        d = int(text.strip())
        if 2 <= d <= 6:
            return d, None
        return None, "Please choose between 2 and 6 days per week."
    except ValueError:
        return None, "Please enter a number between 2 and 6."


def _validate_food_preference(text: str) -> tuple:
    t = text.lower().strip()
    if t in ("veg", "vegetarian", "v"):
        return "veg", None
    elif t in ("non-veg", "nonveg", "non veg", "nv", "non-vegetarian", "nonvegetarian"):
        return "non-veg", None
    return None, "Please choose **Veg** or **Non-Veg**."


def _validate_meals_per_day(text: str) -> tuple:
    try:
        m = int(text.strip())
        if 3 <= m <= 5:
            return m, None
        return None, "Please choose 3, 4, or 5 meals per day."
    except ValueError:
        return None, "Please enter 3, 4, or 5."


def _validate_calorie_target(text: str) -> tuple:
    t = text.lower().strip()
    if t in ("auto", "skip", "calculate", "auto-calculate", "0"):
        return None, None  # None value means auto-calculate
    try:
        cal = int(t)
        if 1000 <= cal <= 5000:
            return cal, None
        return None, "Please enter a calorie target between 1000 and 5000, or type **auto**."
    except ValueError:
        return None, "Please enter a number (e.g. 2000) or type **auto**."


VALIDATORS = {
    "age": _validate_age,
    "gender": _validate_gender,
    "height": _validate_height,
    "weight": _validate_weight,
    "fitness_level": _validate_fitness_level,
    "goal": _validate_goal,
    "days_per_week": _validate_days,
    "food_preference": _validate_food_preference,
    "meals_per_day": _validate_meals_per_day,
    "calorie_target": _validate_calorie_target,
}


# --- API Endpoints ---

@app.post("/api/chat")
async def chat(req: ChatRequest):
    message = req.message.strip()
    state = req.state or {}
    current_step = state.get("step", "greeting")

    # Handle greeting (first message)
    if current_step == "greeting":
        state["step"] = "age"
        return {"reply": PROMPTS["greeting"], "state": state, "plan": None, "diet_plan": None}

    # Handle confirmation step
    if current_step == "confirm":
        if message.lower() in ("yes", "y", "yeah", "yep", "correct", "sure", "ok"):
            plan = generate_plan(state)
            diet_plan = generate_diet_plan(state)
            state["step"] = "done"
            return {
                "reply": "Here's your personalized workout and diet plan!",
                "state": state,
                "plan": plan,
                "diet_plan": diet_plan,
            }
        elif message.lower() in ("no", "n", "nope", "restart", "start over"):
            state = {"step": "age"}
            return {
                "reply": "No problem! Let's start over.\n\n**How old are you?** (in years)",
                "state": state,
                "plan": None,
                "diet_plan": None,
            }
        else:
            return {
                "reply": "Please type **yes** to generate your plan or **no** to start over.",
                "state": state,
                "plan": None,
                "diet_plan": None,
            }

    # Handle done step - allow regeneration or restart
    if current_step == "done":
        lower = message.lower()
        if any(w in lower for w in ["new", "restart", "start over", "again", "different"]):
            state = {"step": "age"}
            return {
                "reply": "Let's create a new plan!\n\n**How old are you?** (in years)",
                "state": state,
                "plan": None,
                "diet_plan": None,
            }
        elif any(w in lower for w in ["regenerate", "refresh", "another", "remix"]):
            plan = generate_plan(state)
            diet_plan = generate_diet_plan(state)
            return {
                "reply": "Here's a freshly generated workout and diet plan with new selections!",
                "state": state,
                "plan": plan,
                "diet_plan": diet_plan,
            }
        else:
            return {
                "reply": (
                    "Your workout and diet plans have been generated! You can:\n"
                    "• Type **regenerate** for a new variation\n"
                    "• Type **restart** to create a plan with different details"
                ),
                "state": state,
                "plan": None,
                "diet_plan": None,
            }

    # Validate current input
    validator = VALIDATORS.get(current_step)
    if validator:
        value, error = validator(message)
        if error:
            return {"reply": error, "state": state, "plan": None, "diet_plan": None}
        state[current_step] = value

    # Move to next step
    step_index = STEPS.index(current_step)
    next_step = STEPS[step_index + 1]
    state["step"] = next_step

    # Get prompt for next step
    if next_step == "confirm":
        reply = _make_confirmation(state)
    elif next_step in PROMPTS:
        reply = PROMPTS[next_step]
    else:
        reply = "Something went wrong. Type **restart** to begin again."

    return {"reply": reply, "state": state, "plan": None, "diet_plan": None}


@app.post("/api/generate-plan")
async def generate_plan_endpoint(req: PlanRequest):
    plan = generate_plan(req.user_data)
    diet_plan = generate_diet_plan(req.user_data)
    return {"plan": plan, "diet_plan": diet_plan}


@app.post("/api/regenerate-plan")
async def regenerate_plan_endpoint(req: RegenerateRequest):
    user_data = req.user_data
    if req.modifications:
        goal = classify_goal(req.modifications)
        user_data["goal"] = goal
    plan = generate_plan(user_data)
    diet_plan = generate_diet_plan(user_data)
    return {"plan": plan, "diet_plan": diet_plan}


# Serve static files
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def root():
    return FileResponse("static/index.html")


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
