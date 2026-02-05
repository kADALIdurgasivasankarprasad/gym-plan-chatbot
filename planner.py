"""
Workout Plan Generator - Rule-based + heuristic workout plan generation.
Classifies user goals, calculates fitness category, and generates personalized weekly plans.
"""

import random
from workout_data import (
    EXERCISES,
    TRAINING_PARAMS,
    SPLIT_TEMPLATES,
    EXERCISES_PER_GROUP,
    WARMUP,
    COOLDOWN,
)

# Keywords for goal classification
GOAL_KEYWORDS = {
    "muscle_gain": [
        "muscle", "gain", "bulk", "mass", "build", "grow", "size",
        "strength", "strong", "bigger", "hypertrophy", "bodybuilding",
        "put on", "pack on", "lean mass",
    ],
    "fat_loss": [
        "fat", "lose", "loss", "weight", "cut", "lean", "slim",
        "tone", "toned", "shred", "burn", "cardio", "thin",
        "diet", "calories", "shed", "drop",
    ],
    "maintenance": [
        "maintain", "maintenance", "keep", "stay", "fit", "healthy",
        "general", "fitness", "active", "shape", "routine", "wellness",
    ],
}


def classify_goal(user_input: str) -> str:
    """Classify user's fitness goal from free-text input."""
    text = user_input.lower().strip()
    scores = {"muscle_gain": 0, "fat_loss": 0, "maintenance": 0}

    for goal, keywords in GOAL_KEYWORDS.items():
        for keyword in keywords:
            if keyword in text:
                scores[goal] += 1

    best_goal = max(scores, key=scores.get)
    if scores[best_goal] == 0:
        return "maintenance"
    return best_goal


def calculate_bmi(height_cm: float, weight_kg: float) -> float:
    """Calculate BMI from height (cm) and weight (kg)."""
    height_m = height_cm / 100
    if height_m <= 0:
        return 0
    return round(weight_kg / (height_m ** 2), 1)


def get_bmi_category(bmi: float) -> str:
    """Return BMI category string."""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


def determine_fitness_category(age: int, bmi: float, fitness_level: str) -> str:
    """
    Determine effective fitness category based on age, BMI, and self-reported level.
    Adjusts downward for safety when age or BMI indicate risk.
    """
    level = fitness_level.lower().strip()

    # Normalize input
    if level in ("beginner", "newbie", "starter", "new", "1"):
        base = "beginner"
    elif level in ("intermediate", "moderate", "mid", "2"):
        base = "intermediate"
    elif level in ("advanced", "expert", "pro", "experienced", "3"):
        base = "advanced"
    else:
        base = "beginner"

    # Safety adjustments: downgrade for older users or extreme BMI
    if age > 55 or age < 16:
        if base == "advanced":
            base = "intermediate"
        elif base == "intermediate":
            base = "beginner"

    if bmi > 35 or bmi < 16:
        if base == "advanced":
            base = "intermediate"
        elif base == "intermediate":
            base = "beginner"

    return base


def _select_exercises(muscle_group: str, fitness_level: str, count: int) -> list:
    """Select appropriate exercises for a muscle group and fitness level."""
    available = EXERCISES.get(muscle_group, [])
    if not available:
        return []

    difficulty_order = {
        "beginner": ["beginner"],
        "intermediate": ["beginner", "intermediate"],
        "advanced": ["beginner", "intermediate", "advanced"],
    }

    allowed_difficulties = difficulty_order.get(fitness_level, ["beginner"])
    suitable = [e for e in available if e["difficulty"] in allowed_difficulties]

    if not suitable:
        suitable = [e for e in available if e["difficulty"] == "beginner"]

    # Prefer compound exercises first, then isolation
    compounds = [e for e in suitable if e["type"] == "compound"]
    isolations = [e for e in suitable if e["type"] == "isolation"]
    cardio_exs = [e for e in suitable if e["type"] == "cardio"]

    ordered = compounds + isolations + cardio_exs
    random.shuffle(compounds)
    random.shuffle(isolations)
    random.shuffle(cardio_exs)
    ordered = compounds + isolations + cardio_exs

    return ordered[:count]


def generate_plan(user_data: dict) -> dict:
    """
    Generate a personalized weekly workout plan.

    user_data keys:
        age (int), height (float cm), weight (float kg),
        fitness_level (str), goal (str), days_per_week (int)

    Returns a dict with the full workout plan.
    """
    age = int(user_data.get("age", 25))
    height = float(user_data.get("height", 170))
    weight = float(user_data.get("weight", 70))
    fitness_level_raw = user_data.get("fitness_level", "beginner")
    goal_raw = user_data.get("goal", "maintenance")
    days = int(user_data.get("days_per_week", 3))

    # Clamp days
    days = max(2, min(6, days))

    # Classify goal
    goal = classify_goal(goal_raw) if len(goal_raw) > 15 else goal_raw
    if goal not in TRAINING_PARAMS:
        goal = classify_goal(goal)

    # Calculate BMI
    bmi = calculate_bmi(height, weight)
    bmi_category = get_bmi_category(bmi)

    # Determine effective fitness level
    fitness_level = determine_fitness_category(age, bmi, fitness_level_raw)

    # Get training parameters
    params = TRAINING_PARAMS[goal][fitness_level]

    # Get split template
    split = SPLIT_TEMPLATES[days][goal]

    # Number of exercises per group
    ex_count = EXERCISES_PER_GROUP[fitness_level]

    # Build the plan
    weekly_plan = []
    for day_template in split:
        day_exercises = []
        for group in day_template["muscle_groups"]:
            exercises = _select_exercises(group, fitness_level, ex_count)
            for ex in exercises:
                if ex["type"] == "cardio":
                    day_exercises.append({
                        "exercise": ex["name"],
                        "muscle_group": group,
                        "duration": params["cardio_duration"],
                        "equipment": ex["equipment"],
                        "type": "cardio",
                    })
                else:
                    day_exercises.append({
                        "exercise": ex["name"],
                        "muscle_group": group,
                        "sets": params["sets"],
                        "reps": params["reps"],
                        "rest": params["rest"],
                        "equipment": ex["equipment"],
                        "type": "strength",
                    })

        weekly_plan.append({
            "day": day_template["day"],
            "label": day_template["label"],
            "exercises": day_exercises,
        })

    # Rest days
    rest_days = 7 - days
    rest_note = f"Rest on the remaining {rest_days} day{'s' if rest_days != 1 else ''}. "
    if goal == "fat_loss":
        rest_note += "Light walking (20-30 min) is encouraged on rest days."
    elif goal == "muscle_gain":
        rest_note += "Focus on recovery, sleep, and nutrition on rest days."
    else:
        rest_note += "Stay lightly active with walking or stretching on rest days."

    return {
        "user_summary": {
            "age": age,
            "height_cm": height,
            "weight_kg": weight,
            "bmi": bmi,
            "bmi_category": bmi_category,
            "fitness_level": fitness_level,
            "goal": goal.replace("_", " ").title(),
            "days_per_week": days,
        },
        "warmup": WARMUP[fitness_level],
        "cooldown": COOLDOWN[fitness_level],
        "weekly_plan": weekly_plan,
        "rest_days": rest_note,
        "tips": _get_tips(goal, fitness_level),
    }


def _get_tips(goal: str, fitness_level: str) -> list:
    """Return goal- and level-specific tips."""
    tips = []

    if fitness_level == "beginner":
        tips.append("Focus on learning proper form before increasing weight.")
        tips.append("Start with lighter weights and gradually progress each week.")
        tips.append("Don't skip warm-up and cool-down to prevent injuries.")

    if goal == "muscle_gain":
        tips.append("Aim for a caloric surplus of 300-500 calories per day.")
        tips.append("Consume 1.6-2.2g of protein per kg of bodyweight daily.")
        tips.append("Get 7-9 hours of sleep for optimal muscle recovery.")
        tips.append("Progressive overload: increase weight or reps each week.")
    elif goal == "fat_loss":
        tips.append("Maintain a moderate caloric deficit of 300-500 calories per day.")
        tips.append("Keep protein intake high (1.6-2g per kg) to preserve muscle.")
        tips.append("Stay hydrated - drink at least 2-3 liters of water daily.")
        tips.append("Prioritize consistency over intensity.")
    else:
        tips.append("Eat a balanced diet to maintain your current weight.")
        tips.append("Stay consistent with your workout schedule.")
        tips.append("Mix up exercises every 4-6 weeks to avoid plateaus.")

    return tips
