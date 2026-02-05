# Gym Plan Chatbot

A conversational AI chatbot that generates **personalized workout and diet plans** based on your body stats, fitness goals, and food preferences. Built with Python (FastAPI) and vanilla HTML/CSS/JS.

---

## What It Does

You chat with the bot step-by-step. It asks for your details and then generates:

1. **Workout Plan** - A full weekly exercise schedule (strength + cardio) tailored to your fitness level and goal
2. **Diet Plan** - A daily Indian meal plan with interactive food selection

### Key Features

- **Smart suggestions** - The diet plan pre-selects foods based on your goal (e.g., high-protein foods for muscle gain)
- **Interactive food selection** - Check/uncheck any food item; calorie totals and progress bars update instantly
- **Quick-reply buttons** - No typing needed for most questions (gender, goal, food preference, etc.)
- **Calorie progress bars** - Green when on target, yellow when off
- **Download as HTML** - Export your full workout + diet plan as a printable file
- **Supports Veg & Non-Veg** - Indian-focused food database with 80+ items
- **3, 4, or 5 meals/day** - Flexible meal distribution

---

## Project Structure

```
gym plan chatbot/
├── main.py              # FastAPI server + chatbot conversation logic
├── planner.py           # Workout plan generator
├── workout_data.py      # Exercise database (strength + cardio)
├── diet_planner.py      # Diet plan generator (calorie calc + food selection)
├── diet_data.py         # Food database (veg & non-veg Indian foods)
├── requirements.txt     # Python dependencies
└── static/
    ├── index.html       # Chat UI page
    ├── script.js        # Frontend logic (rendering, checkboxes, download)
    └── style.css        # Dark theme styling
```

### How The Files Work Together

```
Browser (index.html + script.js + style.css)
    │
    │  POST /api/chat  (sends user message + conversation state)
    ▼
main.py (FastAPI server)
    │
    │  Validates input, tracks conversation steps
    │  When all info collected:
    │
    ├──► planner.py ──► workout_data.py    → Workout Plan (JSON)
    │
    └──► diet_planner.py ──► diet_data.py  → Diet Plan (JSON)
    │
    ▼
Browser receives both plans and renders them
```

---

## How To Run

### Prerequisites

- **Python 3.10 or higher** - [Download here](https://www.python.org/downloads/)
  - During installation on Windows, make sure to check **"Add Python to PATH"**

### Step 1: Download the project

Download or clone this project to your computer. Open a terminal (Command Prompt on Windows, Terminal on Mac/Linux) and navigate to the project folder:

```bash
cd "C:\path\to\gym plan chatbot"
```

Replace the path with wherever you saved the project.

### Step 2: Install dependencies

Run this command to install the required Python packages:

```bash
pip install -r requirements.txt
```

This installs:
- **FastAPI** - The web framework that runs the server
- **Uvicorn** - The server that serves the app

### Step 3: Start the server

```bash
python main.py
```

You should see output like:

```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

### Step 4: Open in browser

Open your web browser and go to:

```
http://localhost:8000
```

You'll see the chatbot. Start chatting!

### Step 5: Stop the server

Press `Ctrl + C` in the terminal to stop the server.

---

## How To Use

1. The chatbot greets you and asks for your **age**
2. Answer each question (type or click the quick-reply buttons):
   - Age, Gender, Height, Weight
   - Fitness Level (Beginner / Intermediate / Advanced)
   - Goal (Muscle Gain / Fat Loss / Maintenance)
   - Days per week you can work out
   - Food preference (Veg / Non-Veg)
   - Meals per day (3, 4, or 5)
   - Calorie target (or Auto to let it calculate)
3. Confirm your details by clicking **Yes**
4. Your **workout plan** and **diet plan** appear

### Customizing Your Diet

- Each meal shows **all available food options** with checkboxes
- Suggested foods are **pre-checked** based on your goal
- **Check or uncheck** any food to customize your diet
- The calorie bar and totals **update instantly** as you toggle foods
- Green bar = on target (90-110%), Yellow bar = off target

### Downloading Your Plan

Click the **Download Plan** button to save your workout + diet plan as an HTML file. Only your **checked foods** are included in the download.

### Regenerating

- Type **regenerate** to get a new plan with different food/exercise selections
- Type **restart** to start over with different body stats

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `python` command not found | Make sure Python is installed and added to PATH. Try `python3` instead. |
| `pip` command not found | Try `python -m pip install -r requirements.txt` |
| Port 8000 already in use | Another program is using port 8000. Close it, or change the port in `main.py` (last line) |
| Page won't load | Make sure the server is running (you should see "Application startup complete" in the terminal) |
| Diet plan looks wrong | Try clicking **regenerate** to get fresh food selections |

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Backend | Python, FastAPI |
| Server | Uvicorn |
| Frontend | HTML, CSS, JavaScript (no frameworks) |
| Styling | Custom dark theme, responsive design |
| Data | Static Python dictionaries (no database needed) |
