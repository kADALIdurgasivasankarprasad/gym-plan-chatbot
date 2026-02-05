"""
Exercise dataset and workout templates for the Gym Plan Chatbot.
Categorized exercises with difficulty levels, equipment, and goal-based templates.
"""

EXERCISES = {
    "chest": [
        {"name": "Push-ups", "difficulty": "beginner", "equipment": "none", "type": "compound"},
        {"name": "Incline Push-ups", "difficulty": "beginner", "equipment": "none", "type": "compound"},
        {"name": "Dumbbell Bench Press", "difficulty": "beginner", "equipment": "dumbbells", "type": "compound"},
        {"name": "Flat Barbell Bench Press", "difficulty": "intermediate", "equipment": "barbell", "type": "compound"},
        {"name": "Incline Dumbbell Press", "difficulty": "intermediate", "equipment": "dumbbells", "type": "compound"},
        {"name": "Dumbbell Flyes", "difficulty": "intermediate", "equipment": "dumbbells", "type": "isolation"},
        {"name": "Cable Crossovers", "difficulty": "intermediate", "equipment": "cables", "type": "isolation"},
        {"name": "Decline Barbell Press", "difficulty": "advanced", "equipment": "barbell", "type": "compound"},
        {"name": "Weighted Dips (Chest)", "difficulty": "advanced", "equipment": "dip bar", "type": "compound"},
    ],
    "back": [
        {"name": "Bodyweight Rows", "difficulty": "beginner", "equipment": "bar", "type": "compound"},
        {"name": "Lat Pulldowns", "difficulty": "beginner", "equipment": "machine", "type": "compound"},
        {"name": "Seated Cable Rows", "difficulty": "beginner", "equipment": "cables", "type": "compound"},
        {"name": "Barbell Rows", "difficulty": "intermediate", "equipment": "barbell", "type": "compound"},
        {"name": "Dumbbell Rows", "difficulty": "intermediate", "equipment": "dumbbells", "type": "compound"},
        {"name": "Pull-ups", "difficulty": "intermediate", "equipment": "bar", "type": "compound"},
        {"name": "T-Bar Rows", "difficulty": "intermediate", "equipment": "barbell", "type": "compound"},
        {"name": "Deadlifts", "difficulty": "advanced", "equipment": "barbell", "type": "compound"},
        {"name": "Weighted Pull-ups", "difficulty": "advanced", "equipment": "bar", "type": "compound"},
    ],
    "shoulders": [
        {"name": "Dumbbell Lateral Raises", "difficulty": "beginner", "equipment": "dumbbells", "type": "isolation"},
        {"name": "Dumbbell Shoulder Press", "difficulty": "beginner", "equipment": "dumbbells", "type": "compound"},
        {"name": "Front Raises", "difficulty": "beginner", "equipment": "dumbbells", "type": "isolation"},
        {"name": "Overhead Barbell Press", "difficulty": "intermediate", "equipment": "barbell", "type": "compound"},
        {"name": "Arnold Press", "difficulty": "intermediate", "equipment": "dumbbells", "type": "compound"},
        {"name": "Face Pulls", "difficulty": "intermediate", "equipment": "cables", "type": "isolation"},
        {"name": "Reverse Flyes", "difficulty": "intermediate", "equipment": "dumbbells", "type": "isolation"},
        {"name": "Barbell Upright Rows", "difficulty": "advanced", "equipment": "barbell", "type": "compound"},
        {"name": "Handstand Push-ups", "difficulty": "advanced", "equipment": "none", "type": "compound"},
    ],
    "legs": [
        {"name": "Bodyweight Squats", "difficulty": "beginner", "equipment": "none", "type": "compound"},
        {"name": "Leg Press", "difficulty": "beginner", "equipment": "machine", "type": "compound"},
        {"name": "Leg Curls", "difficulty": "beginner", "equipment": "machine", "type": "isolation"},
        {"name": "Leg Extensions", "difficulty": "beginner", "equipment": "machine", "type": "isolation"},
        {"name": "Walking Lunges", "difficulty": "beginner", "equipment": "none", "type": "compound"},
        {"name": "Barbell Squats", "difficulty": "intermediate", "equipment": "barbell", "type": "compound"},
        {"name": "Romanian Deadlifts", "difficulty": "intermediate", "equipment": "barbell", "type": "compound"},
        {"name": "Bulgarian Split Squats", "difficulty": "intermediate", "equipment": "dumbbells", "type": "compound"},
        {"name": "Calf Raises", "difficulty": "beginner", "equipment": "machine", "type": "isolation"},
        {"name": "Front Squats", "difficulty": "advanced", "equipment": "barbell", "type": "compound"},
        {"name": "Barbell Hip Thrusts", "difficulty": "advanced", "equipment": "barbell", "type": "compound"},
    ],
    "arms": [
        {"name": "Dumbbell Bicep Curls", "difficulty": "beginner", "equipment": "dumbbells", "type": "isolation"},
        {"name": "Tricep Dips (Bench)", "difficulty": "beginner", "equipment": "bench", "type": "compound"},
        {"name": "Hammer Curls", "difficulty": "beginner", "equipment": "dumbbells", "type": "isolation"},
        {"name": "Tricep Pushdowns", "difficulty": "beginner", "equipment": "cables", "type": "isolation"},
        {"name": "Barbell Curls", "difficulty": "intermediate", "equipment": "barbell", "type": "isolation"},
        {"name": "Skull Crushers", "difficulty": "intermediate", "equipment": "barbell", "type": "isolation"},
        {"name": "Concentration Curls", "difficulty": "intermediate", "equipment": "dumbbells", "type": "isolation"},
        {"name": "Overhead Tricep Extension", "difficulty": "intermediate", "equipment": "dumbbells", "type": "isolation"},
        {"name": "Preacher Curls", "difficulty": "advanced", "equipment": "barbell", "type": "isolation"},
        {"name": "Close-Grip Bench Press", "difficulty": "advanced", "equipment": "barbell", "type": "compound"},
    ],
    "core": [
        {"name": "Crunches", "difficulty": "beginner", "equipment": "none", "type": "isolation"},
        {"name": "Plank", "difficulty": "beginner", "equipment": "none", "type": "isolation"},
        {"name": "Dead Bugs", "difficulty": "beginner", "equipment": "none", "type": "isolation"},
        {"name": "Mountain Climbers", "difficulty": "beginner", "equipment": "none", "type": "compound"},
        {"name": "Russian Twists", "difficulty": "intermediate", "equipment": "none", "type": "isolation"},
        {"name": "Hanging Leg Raises", "difficulty": "intermediate", "equipment": "bar", "type": "isolation"},
        {"name": "Cable Woodchops", "difficulty": "intermediate", "equipment": "cables", "type": "compound"},
        {"name": "Ab Rollouts", "difficulty": "advanced", "equipment": "ab wheel", "type": "isolation"},
        {"name": "Dragon Flags", "difficulty": "advanced", "equipment": "bench", "type": "isolation"},
    ],
    "cardio": [
        {"name": "Walking (brisk)", "difficulty": "beginner", "equipment": "none", "type": "cardio"},
        {"name": "Stationary Bike", "difficulty": "beginner", "equipment": "machine", "type": "cardio"},
        {"name": "Elliptical", "difficulty": "beginner", "equipment": "machine", "type": "cardio"},
        {"name": "Jogging", "difficulty": "intermediate", "equipment": "none", "type": "cardio"},
        {"name": "Jump Rope", "difficulty": "intermediate", "equipment": "jump rope", "type": "cardio"},
        {"name": "Rowing Machine", "difficulty": "intermediate", "equipment": "machine", "type": "cardio"},
        {"name": "Stair Climber", "difficulty": "intermediate", "equipment": "machine", "type": "cardio"},
        {"name": "Sprints", "difficulty": "advanced", "equipment": "none", "type": "cardio"},
        {"name": "Battle Ropes", "difficulty": "advanced", "equipment": "battle ropes", "type": "cardio"},
    ],
}

# Sets, reps, and rest periods based on goal and fitness level
TRAINING_PARAMS = {
    "muscle_gain": {
        "beginner": {"sets": 3, "reps": "10-12", "rest": "60-90 sec", "cardio_duration": "10 min"},
        "intermediate": {"sets": 4, "reps": "8-12", "rest": "60-90 sec", "cardio_duration": "15 min"},
        "advanced": {"sets": 4, "reps": "6-10", "rest": "90-120 sec", "cardio_duration": "15 min"},
    },
    "fat_loss": {
        "beginner": {"sets": 3, "reps": "12-15", "rest": "30-45 sec", "cardio_duration": "20 min"},
        "intermediate": {"sets": 3, "reps": "12-15", "rest": "30-45 sec", "cardio_duration": "25 min"},
        "advanced": {"sets": 4, "reps": "15-20", "rest": "20-30 sec", "cardio_duration": "30 min"},
    },
    "maintenance": {
        "beginner": {"sets": 3, "reps": "10-12", "rest": "60 sec", "cardio_duration": "15 min"},
        "intermediate": {"sets": 3, "reps": "10-12", "rest": "60 sec", "cardio_duration": "20 min"},
        "advanced": {"sets": 3, "reps": "8-12", "rest": "60-90 sec", "cardio_duration": "20 min"},
    },
}

# Workout split templates based on days per week
SPLIT_TEMPLATES = {
    2: {
        "muscle_gain": [
            {"day": "Day 1", "label": "Upper Body", "muscle_groups": ["chest", "back", "shoulders", "arms"]},
            {"day": "Day 2", "label": "Lower Body & Core", "muscle_groups": ["legs", "core"]},
        ],
        "fat_loss": [
            {"day": "Day 1", "label": "Full Body + Cardio", "muscle_groups": ["chest", "back", "legs", "core", "cardio"]},
            {"day": "Day 2", "label": "Full Body + Cardio", "muscle_groups": ["shoulders", "legs", "arms", "core", "cardio"]},
        ],
        "maintenance": [
            {"day": "Day 1", "label": "Upper Body", "muscle_groups": ["chest", "back", "shoulders", "arms"]},
            {"day": "Day 2", "label": "Lower Body & Core", "muscle_groups": ["legs", "core"]},
        ],
    },
    3: {
        "muscle_gain": [
            {"day": "Day 1", "label": "Push (Chest, Shoulders, Triceps)", "muscle_groups": ["chest", "shoulders", "arms"]},
            {"day": "Day 2", "label": "Pull (Back, Biceps)", "muscle_groups": ["back", "arms"]},
            {"day": "Day 3", "label": "Legs & Core", "muscle_groups": ["legs", "core"]},
        ],
        "fat_loss": [
            {"day": "Day 1", "label": "Upper Body + Cardio", "muscle_groups": ["chest", "back", "shoulders", "cardio"]},
            {"day": "Day 2", "label": "Lower Body + Cardio", "muscle_groups": ["legs", "core", "cardio"]},
            {"day": "Day 3", "label": "Full Body + Cardio", "muscle_groups": ["chest", "back", "legs", "cardio"]},
        ],
        "maintenance": [
            {"day": "Day 1", "label": "Push", "muscle_groups": ["chest", "shoulders", "arms"]},
            {"day": "Day 2", "label": "Pull", "muscle_groups": ["back", "arms"]},
            {"day": "Day 3", "label": "Legs & Core", "muscle_groups": ["legs", "core"]},
        ],
    },
    4: {
        "muscle_gain": [
            {"day": "Day 1", "label": "Chest & Triceps", "muscle_groups": ["chest", "arms"]},
            {"day": "Day 2", "label": "Back & Biceps", "muscle_groups": ["back", "arms"]},
            {"day": "Day 3", "label": "Shoulders & Core", "muscle_groups": ["shoulders", "core"]},
            {"day": "Day 4", "label": "Legs & Core", "muscle_groups": ["legs", "core"]},
        ],
        "fat_loss": [
            {"day": "Day 1", "label": "Upper Body + Cardio", "muscle_groups": ["chest", "back", "cardio"]},
            {"day": "Day 2", "label": "Lower Body + Cardio", "muscle_groups": ["legs", "core", "cardio"]},
            {"day": "Day 3", "label": "Upper Body + Cardio", "muscle_groups": ["shoulders", "arms", "cardio"]},
            {"day": "Day 4", "label": "Full Body + Cardio", "muscle_groups": ["legs", "core", "cardio"]},
        ],
        "maintenance": [
            {"day": "Day 1", "label": "Chest & Triceps", "muscle_groups": ["chest", "arms"]},
            {"day": "Day 2", "label": "Back & Biceps", "muscle_groups": ["back", "arms"]},
            {"day": "Day 3", "label": "Shoulders & Core", "muscle_groups": ["shoulders", "core"]},
            {"day": "Day 4", "label": "Legs & Core", "muscle_groups": ["legs", "core"]},
        ],
    },
    5: {
        "muscle_gain": [
            {"day": "Day 1", "label": "Chest", "muscle_groups": ["chest"]},
            {"day": "Day 2", "label": "Back", "muscle_groups": ["back"]},
            {"day": "Day 3", "label": "Shoulders & Core", "muscle_groups": ["shoulders", "core"]},
            {"day": "Day 4", "label": "Legs", "muscle_groups": ["legs"]},
            {"day": "Day 5", "label": "Arms & Core", "muscle_groups": ["arms", "core"]},
        ],
        "fat_loss": [
            {"day": "Day 1", "label": "Chest & Cardio", "muscle_groups": ["chest", "cardio"]},
            {"day": "Day 2", "label": "Back & Cardio", "muscle_groups": ["back", "cardio"]},
            {"day": "Day 3", "label": "Legs & Cardio", "muscle_groups": ["legs", "cardio"]},
            {"day": "Day 4", "label": "Shoulders & Arms", "muscle_groups": ["shoulders", "arms", "cardio"]},
            {"day": "Day 5", "label": "Full Body HIIT", "muscle_groups": ["legs", "core", "cardio"]},
        ],
        "maintenance": [
            {"day": "Day 1", "label": "Chest & Triceps", "muscle_groups": ["chest", "arms"]},
            {"day": "Day 2", "label": "Back & Biceps", "muscle_groups": ["back", "arms"]},
            {"day": "Day 3", "label": "Legs", "muscle_groups": ["legs"]},
            {"day": "Day 4", "label": "Shoulders & Core", "muscle_groups": ["shoulders", "core"]},
            {"day": "Day 5", "label": "Full Body", "muscle_groups": ["chest", "back", "legs"]},
        ],
    },
    6: {
        "muscle_gain": [
            {"day": "Day 1", "label": "Push (Chest focus)", "muscle_groups": ["chest", "shoulders"]},
            {"day": "Day 2", "label": "Pull (Back focus)", "muscle_groups": ["back", "arms"]},
            {"day": "Day 3", "label": "Legs", "muscle_groups": ["legs"]},
            {"day": "Day 4", "label": "Push (Shoulder focus)", "muscle_groups": ["shoulders", "chest"]},
            {"day": "Day 5", "label": "Pull (Arms focus)", "muscle_groups": ["back", "arms"]},
            {"day": "Day 6", "label": "Legs & Core", "muscle_groups": ["legs", "core"]},
        ],
        "fat_loss": [
            {"day": "Day 1", "label": "Push + Cardio", "muscle_groups": ["chest", "shoulders", "cardio"]},
            {"day": "Day 2", "label": "Pull + Cardio", "muscle_groups": ["back", "arms", "cardio"]},
            {"day": "Day 3", "label": "Legs + Cardio", "muscle_groups": ["legs", "cardio"]},
            {"day": "Day 4", "label": "Upper Body + Cardio", "muscle_groups": ["chest", "shoulders", "cardio"]},
            {"day": "Day 5", "label": "Lower Body + Cardio", "muscle_groups": ["legs", "core", "cardio"]},
            {"day": "Day 6", "label": "Full Body HIIT", "muscle_groups": ["chest", "back", "legs", "cardio"]},
        ],
        "maintenance": [
            {"day": "Day 1", "label": "Push", "muscle_groups": ["chest", "shoulders"]},
            {"day": "Day 2", "label": "Pull", "muscle_groups": ["back", "arms"]},
            {"day": "Day 3", "label": "Legs", "muscle_groups": ["legs"]},
            {"day": "Day 4", "label": "Push", "muscle_groups": ["shoulders", "chest"]},
            {"day": "Day 5", "label": "Pull", "muscle_groups": ["back", "arms"]},
            {"day": "Day 6", "label": "Legs & Core", "muscle_groups": ["legs", "core"]},
        ],
    },
}

# Number of exercises per muscle group per workout day
EXERCISES_PER_GROUP = {
    "beginner": 2,
    "intermediate": 3,
    "advanced": 4,
}

# Warm-up recommendations
WARMUP = {
    "beginner": "5 minutes of light cardio (walking or stationary bike) + dynamic stretching",
    "intermediate": "5-10 minutes of moderate cardio + dynamic stretching + warm-up sets",
    "advanced": "10 minutes of cardio + dynamic stretching + progressive warm-up sets",
}

# Cool-down recommendations
COOLDOWN = {
    "beginner": "5 minutes of walking + full body static stretching (hold each stretch 20-30 seconds)",
    "intermediate": "5 minutes of light cardio + static stretching + foam rolling",
    "advanced": "5-10 minutes of light cardio + deep stretching + foam rolling + mobility work",
}
