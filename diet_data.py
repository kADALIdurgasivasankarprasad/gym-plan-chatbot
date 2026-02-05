"""
Indian-focused food database and diet configuration for the Gym Plan Chatbot.
Organized by meal type with macro information for personalized diet plan generation.
"""

# --- Vegetarian Foods ---

VEG_FOODS = {
    "breakfast": [
        {"name": "Poha (Flattened Rice)", "quantity": 1, "unit": "bowl", "calories": 250, "protein_g": 5, "carbs_g": 45, "fat_g": 6, "fiber_g": 2, "category": "carb"},
        {"name": "Idli (4 pcs) with Sambar", "quantity": 4, "unit": "pcs", "calories": 300, "protein_g": 9, "carbs_g": 52, "fat_g": 5, "fiber_g": 3, "category": "carb"},
        {"name": "Moong Dal Chilla", "quantity": 2, "unit": "pcs", "calories": 200, "protein_g": 14, "carbs_g": 24, "fat_g": 4, "fiber_g": 4, "category": "protein"},
        {"name": "Oats with Milk", "quantity": 1, "unit": "bowl", "calories": 280, "protein_g": 12, "carbs_g": 40, "fat_g": 8, "fiber_g": 5, "category": "fiber"},
        {"name": "Upma", "quantity": 1, "unit": "bowl", "calories": 230, "protein_g": 6, "carbs_g": 38, "fat_g": 7, "fiber_g": 3, "category": "carb"},
        {"name": "Besan Chilla", "quantity": 2, "unit": "pcs", "calories": 220, "protein_g": 12, "carbs_g": 26, "fat_g": 8, "fiber_g": 4, "category": "protein"},
        {"name": "Paneer Paratha", "quantity": 1, "unit": "pc", "calories": 320, "protein_g": 14, "carbs_g": 36, "fat_g": 14, "fiber_g": 2, "category": "protein"},
        {"name": "Dosa with Chutney", "quantity": 2, "unit": "pcs", "calories": 260, "protein_g": 6, "carbs_g": 44, "fat_g": 7, "fiber_g": 2, "category": "carb"},
        {"name": "Sprouts Salad", "quantity": 1, "unit": "bowl", "calories": 180, "protein_g": 12, "carbs_g": 24, "fat_g": 3, "fiber_g": 6, "category": "protein"},
        {"name": "Milk with Banana", "quantity": 1, "unit": "glass", "calories": 220, "protein_g": 9, "carbs_g": 36, "fat_g": 5, "fiber_g": 2, "category": "dairy"},
    ],
    "lunch": [
        {"name": "Rice with Dal", "quantity": 1, "unit": "plate", "calories": 400, "protein_g": 14, "carbs_g": 68, "fat_g": 6, "fiber_g": 5, "category": "carb"},
        {"name": "Roti (3) with Paneer Curry", "quantity": 3, "unit": "rotis", "calories": 480, "protein_g": 22, "carbs_g": 52, "fat_g": 18, "fiber_g": 4, "category": "protein"},
        {"name": "Rajma Chawal", "quantity": 1, "unit": "plate", "calories": 450, "protein_g": 16, "carbs_g": 72, "fat_g": 8, "fiber_g": 8, "category": "protein"},
        {"name": "Chole with Rice", "quantity": 1, "unit": "plate", "calories": 460, "protein_g": 15, "carbs_g": 70, "fat_g": 10, "fiber_g": 7, "category": "protein"},
        {"name": "Roti (3) with Mixed Veg", "quantity": 3, "unit": "rotis", "calories": 380, "protein_g": 12, "carbs_g": 58, "fat_g": 10, "fiber_g": 6, "category": "fiber"},
        {"name": "Dal Khichdi with Curd", "quantity": 1, "unit": "plate", "calories": 420, "protein_g": 16, "carbs_g": 62, "fat_g": 10, "fiber_g": 5, "category": "carb"},
        {"name": "Roti (3) with Soya Chunks", "quantity": 3, "unit": "rotis", "calories": 440, "protein_g": 28, "carbs_g": 50, "fat_g": 10, "fiber_g": 5, "category": "protein"},
        {"name": "Veg Biryani", "quantity": 1, "unit": "plate", "calories": 420, "protein_g": 10, "carbs_g": 66, "fat_g": 12, "fiber_g": 4, "category": "carb"},
        {"name": "Roti (3) with Palak Paneer", "quantity": 3, "unit": "rotis", "calories": 470, "protein_g": 20, "carbs_g": 50, "fat_g": 18, "fiber_g": 5, "category": "protein"},
        {"name": "Sambar Rice with Vegetables", "quantity": 1, "unit": "plate", "calories": 390, "protein_g": 14, "carbs_g": 64, "fat_g": 8, "fiber_g": 6, "category": "fiber"},
    ],
    "dinner": [
        {"name": "Roti (2) with Dal Fry", "quantity": 2, "unit": "rotis", "calories": 350, "protein_g": 14, "carbs_g": 50, "fat_g": 8, "fiber_g": 5, "category": "protein"},
        {"name": "Roti (2) with Paneer Bhurji", "quantity": 2, "unit": "rotis", "calories": 400, "protein_g": 20, "carbs_g": 38, "fat_g": 18, "fiber_g": 3, "category": "protein"},
        {"name": "Veg Soup with Multigrain Bread", "quantity": 1, "unit": "bowl", "calories": 250, "protein_g": 8, "carbs_g": 34, "fat_g": 8, "fiber_g": 5, "category": "fiber"},
        {"name": "Khichdi with Papad", "quantity": 1, "unit": "bowl", "calories": 320, "protein_g": 12, "carbs_g": 52, "fat_g": 6, "fiber_g": 4, "category": "carb"},
        {"name": "Roti (2) with Tofu Curry", "quantity": 2, "unit": "rotis", "calories": 370, "protein_g": 22, "carbs_g": 40, "fat_g": 12, "fiber_g": 4, "category": "protein"},
        {"name": "Stuffed Paratha with Curd", "quantity": 2, "unit": "pcs", "calories": 400, "protein_g": 12, "carbs_g": 50, "fat_g": 16, "fiber_g": 3, "category": "carb"},
        {"name": "Roti (2) with Chana Masala", "quantity": 2, "unit": "rotis", "calories": 380, "protein_g": 16, "carbs_g": 54, "fat_g": 8, "fiber_g": 7, "category": "protein"},
        {"name": "Mixed Dal with Rice (small)", "quantity": 1, "unit": "plate", "calories": 360, "protein_g": 14, "carbs_g": 58, "fat_g": 6, "fiber_g": 5, "category": "protein"},
    ],
    "snacks": [
        {"name": "Peanut Butter Toast", "quantity": 2, "unit": "slices", "calories": 250, "protein_g": 10, "carbs_g": 26, "fat_g": 14, "fiber_g": 3, "category": "fat"},
        {"name": "Roasted Chana", "quantity": 1, "unit": "cup", "calories": 180, "protein_g": 10, "carbs_g": 28, "fat_g": 3, "fiber_g": 5, "category": "protein"},
        {"name": "Mixed Nuts", "quantity": 1, "unit": "handful", "calories": 200, "protein_g": 6, "carbs_g": 8, "fat_g": 18, "fiber_g": 3, "category": "fat"},
        {"name": "Fruit Chaat", "quantity": 1, "unit": "bowl", "calories": 150, "protein_g": 2, "carbs_g": 34, "fat_g": 1, "fiber_g": 4, "category": "fruit"},
        {"name": "Paneer Tikka (4 pcs)", "quantity": 4, "unit": "pcs", "calories": 220, "protein_g": 16, "carbs_g": 6, "fat_g": 16, "fiber_g": 1, "category": "protein"},
        {"name": "Curd with Fruits", "quantity": 1, "unit": "bowl", "calories": 180, "protein_g": 8, "carbs_g": 26, "fat_g": 5, "fiber_g": 2, "category": "dairy"},
        {"name": "Makhana (Fox Nuts)", "quantity": 1, "unit": "cup", "calories": 130, "protein_g": 4, "carbs_g": 22, "fat_g": 2, "fiber_g": 2, "category": "fiber"},
        {"name": "Banana Shake", "quantity": 1, "unit": "glass", "calories": 240, "protein_g": 8, "carbs_g": 40, "fat_g": 6, "fiber_g": 2, "category": "dairy"},
        {"name": "Boiled Eggs (whites only, 3)", "quantity": 3, "unit": "whites", "calories": 50, "protein_g": 12, "carbs_g": 0, "fat_g": 0, "fiber_g": 0, "category": "protein"},
        {"name": "Dry Fruit Ladoo", "quantity": 2, "unit": "pcs", "calories": 200, "protein_g": 5, "carbs_g": 24, "fat_g": 10, "fiber_g": 2, "category": "fat"},
    ],
}

# --- Non-Vegetarian Foods (includes some veg items for realistic Indian diet) ---

NON_VEG_FOODS = {
    "breakfast": [
        {"name": "Egg Bhurji (3 eggs) with Toast", "quantity": 3, "unit": "eggs", "calories": 350, "protein_g": 22, "carbs_g": 26, "fat_g": 18, "fiber_g": 2, "category": "protein"},
        {"name": "Boiled Eggs (4) with Bread", "quantity": 4, "unit": "eggs", "calories": 380, "protein_g": 28, "carbs_g": 28, "fat_g": 18, "fiber_g": 1, "category": "protein"},
        {"name": "Omelette (3 eggs) with Paratha", "quantity": 1, "unit": "plate", "calories": 420, "protein_g": 24, "carbs_g": 34, "fat_g": 22, "fiber_g": 2, "category": "protein"},
        {"name": "Poha (Flattened Rice)", "quantity": 1, "unit": "bowl", "calories": 250, "protein_g": 5, "carbs_g": 45, "fat_g": 6, "fiber_g": 2, "category": "carb"},
        {"name": "Oats with Milk", "quantity": 1, "unit": "bowl", "calories": 280, "protein_g": 12, "carbs_g": 40, "fat_g": 8, "fiber_g": 5, "category": "fiber"},
        {"name": "Idli (4 pcs) with Sambar", "quantity": 4, "unit": "pcs", "calories": 300, "protein_g": 9, "carbs_g": 52, "fat_g": 5, "fiber_g": 3, "category": "carb"},
        {"name": "Moong Dal Chilla", "quantity": 2, "unit": "pcs", "calories": 200, "protein_g": 14, "carbs_g": 24, "fat_g": 4, "fiber_g": 4, "category": "protein"},
        {"name": "Egg Dosa", "quantity": 2, "unit": "pcs", "calories": 320, "protein_g": 16, "carbs_g": 38, "fat_g": 12, "fiber_g": 2, "category": "protein"},
        {"name": "Milk with Banana", "quantity": 1, "unit": "glass", "calories": 220, "protein_g": 9, "carbs_g": 36, "fat_g": 5, "fiber_g": 2, "category": "dairy"},
    ],
    "lunch": [
        {"name": "Rice with Chicken Curry", "quantity": 1, "unit": "plate", "calories": 520, "protein_g": 32, "carbs_g": 60, "fat_g": 14, "fiber_g": 3, "category": "protein"},
        {"name": "Roti (3) with Egg Curry", "quantity": 3, "unit": "rotis", "calories": 450, "protein_g": 22, "carbs_g": 50, "fat_g": 16, "fiber_g": 3, "category": "protein"},
        {"name": "Chicken Biryani", "quantity": 1, "unit": "plate", "calories": 550, "protein_g": 30, "carbs_g": 66, "fat_g": 16, "fiber_g": 3, "category": "protein"},
        {"name": "Fish Curry with Rice", "quantity": 1, "unit": "plate", "calories": 480, "protein_g": 28, "carbs_g": 58, "fat_g": 14, "fiber_g": 3, "category": "protein"},
        {"name": "Rajma Chawal", "quantity": 1, "unit": "plate", "calories": 450, "protein_g": 16, "carbs_g": 72, "fat_g": 8, "fiber_g": 8, "category": "protein"},
        {"name": "Roti (3) with Keema", "quantity": 3, "unit": "rotis", "calories": 500, "protein_g": 30, "carbs_g": 48, "fat_g": 18, "fiber_g": 3, "category": "protein"},
        {"name": "Roti (3) with Dal & Salad", "quantity": 3, "unit": "rotis", "calories": 400, "protein_g": 14, "carbs_g": 58, "fat_g": 10, "fiber_g": 6, "category": "fiber"},
        {"name": "Roti (3) with Mixed Veg", "quantity": 3, "unit": "rotis", "calories": 380, "protein_g": 12, "carbs_g": 58, "fat_g": 10, "fiber_g": 6, "category": "fiber"},
        {"name": "Chole with Rice", "quantity": 1, "unit": "plate", "calories": 460, "protein_g": 15, "carbs_g": 70, "fat_g": 10, "fiber_g": 7, "category": "protein"},
    ],
    "dinner": [
        {"name": "Grilled Chicken (200g) with Salad", "quantity": 200, "unit": "g", "calories": 350, "protein_g": 40, "carbs_g": 8, "fat_g": 16, "fiber_g": 3, "category": "protein"},
        {"name": "Roti (2) with Chicken Curry", "quantity": 2, "unit": "rotis", "calories": 420, "protein_g": 28, "carbs_g": 38, "fat_g": 16, "fiber_g": 3, "category": "protein"},
        {"name": "Fish Tikka with Roti (2)", "quantity": 2, "unit": "rotis", "calories": 380, "protein_g": 30, "carbs_g": 34, "fat_g": 14, "fiber_g": 2, "category": "protein"},
        {"name": "Egg Fried Rice", "quantity": 1, "unit": "plate", "calories": 400, "protein_g": 16, "carbs_g": 56, "fat_g": 12, "fiber_g": 3, "category": "carb"},
        {"name": "Roti (2) with Dal Fry", "quantity": 2, "unit": "rotis", "calories": 350, "protein_g": 14, "carbs_g": 50, "fat_g": 8, "fiber_g": 5, "category": "protein"},
        {"name": "Chicken Soup with Bread", "quantity": 1, "unit": "bowl", "calories": 280, "protein_g": 22, "carbs_g": 28, "fat_g": 8, "fiber_g": 3, "category": "protein"},
        {"name": "Tandoori Chicken with Salad", "quantity": 1, "unit": "plate", "calories": 320, "protein_g": 36, "carbs_g": 10, "fat_g": 14, "fiber_g": 3, "category": "protein"},
        {"name": "Roti (2) with Paneer Bhurji", "quantity": 2, "unit": "rotis", "calories": 400, "protein_g": 20, "carbs_g": 38, "fat_g": 18, "fiber_g": 3, "category": "protein"},
    ],
    "snacks": [
        {"name": "Boiled Eggs (3)", "quantity": 3, "unit": "eggs", "calories": 210, "protein_g": 18, "carbs_g": 2, "fat_g": 15, "fiber_g": 0, "category": "protein"},
        {"name": "Chicken Tikka (6 pcs)", "quantity": 6, "unit": "pcs", "calories": 250, "protein_g": 28, "carbs_g": 6, "fat_g": 12, "fiber_g": 1, "category": "protein"},
        {"name": "Peanut Butter Toast", "quantity": 2, "unit": "slices", "calories": 250, "protein_g": 10, "carbs_g": 26, "fat_g": 14, "fiber_g": 3, "category": "fat"},
        {"name": "Mixed Nuts", "quantity": 1, "unit": "handful", "calories": 200, "protein_g": 6, "carbs_g": 8, "fat_g": 18, "fiber_g": 3, "category": "fat"},
        {"name": "Fruit Chaat", "quantity": 1, "unit": "bowl", "calories": 150, "protein_g": 2, "carbs_g": 34, "fat_g": 1, "fiber_g": 4, "category": "fruit"},
        {"name": "Roasted Chana", "quantity": 1, "unit": "cup", "calories": 180, "protein_g": 10, "carbs_g": 28, "fat_g": 3, "fiber_g": 5, "category": "protein"},
        {"name": "Curd with Fruits", "quantity": 1, "unit": "bowl", "calories": 180, "protein_g": 8, "carbs_g": 26, "fat_g": 5, "fiber_g": 2, "category": "dairy"},
        {"name": "Makhana (Fox Nuts)", "quantity": 1, "unit": "cup", "calories": 130, "protein_g": 4, "carbs_g": 22, "fat_g": 2, "fiber_g": 2, "category": "fiber"},
        {"name": "Whey Protein Shake", "quantity": 1, "unit": "scoop", "calories": 120, "protein_g": 24, "carbs_g": 3, "fat_g": 1, "fiber_g": 0, "category": "protein"},
    ],
}

# --- Calorie distribution across meals ---

MEAL_DISTRIBUTION = {
    3: {"Breakfast": 0.30, "Lunch": 0.40, "Dinner": 0.30},
    4: {"Breakfast": 0.25, "Lunch": 0.35, "Dinner": 0.30, "Snacks": 0.10},
    5: {"Breakfast": 0.20, "Mid-Morning Snack": 0.10, "Lunch": 0.30, "Evening Snack": 0.10, "Dinner": 0.30},
}

# --- Activity multiplier based on workout days per week ---

ACTIVITY_MULTIPLIERS = {
    2: 1.375,   # Lightly active
    3: 1.55,    # Moderately active
    4: 1.55,    # Moderately active
    5: 1.725,   # Very active
    6: 1.725,   # Very active
}

# --- Calorie adjustment per goal ---

GOAL_CALORIE_ADJUSTMENT = {
    "muscle_gain": 0.15,     # +15% surplus
    "fat_loss": -0.20,       # -20% deficit
    "maintenance": 0.0,      # no change
}

# --- Goal-specific health tips ---

HEALTH_TIPS = {
    "muscle_gain": [
        "Eat protein within 30-60 minutes after your workout for better recovery.",
        "Aim for 1.6-2.2g of protein per kg of body weight daily for muscle growth.",
        "Don't skip carbs — they fuel your workouts and aid recovery.",
        "Spread your protein intake across all meals for maximum absorption.",
    ],
    "fat_loss": [
        "Drink a glass of water 20 minutes before each meal to control appetite.",
        "Include fiber-rich foods in every meal to stay full longer.",
        "Avoid sugary drinks and packaged juices — stick to water, buttermilk, or green tea.",
        "Eating slowly and mindfully helps you consume fewer calories naturally.",
    ],
    "maintenance": [
        "Keep your meals balanced with protein, carbs, and healthy fats.",
        "Stay hydrated — aim for 2-3 liters of water daily.",
        "Listen to your body's hunger signals instead of eating by the clock.",
        "Include seasonal fruits and vegetables for micronutrient variety.",
    ],
}
