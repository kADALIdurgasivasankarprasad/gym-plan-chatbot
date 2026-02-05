"""
Diet Plan Generator - Calculates calorie needs and generates personalized Indian diet plans.
Uses BMR (Mifflin-St Jeor), TDEE, and goal-based adjustments for meal planning.
"""

import random
from diet_data import (
    VEG_FOODS,
    NON_VEG_FOODS,
    MEAL_DISTRIBUTION,
    ACTIVITY_MULTIPLIERS,
    GOAL_CALORIE_ADJUSTMENT,
    HEALTH_TIPS,
)


def calculate_bmr(weight_kg: float, height_cm: float, age: int, gender: str) -> float:
    """Calculate Basal Metabolic Rate using Mifflin-St Jeor equation."""
    bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age
    if gender == "female":
        bmr -= 161
    else:
        bmr += 5
    return round(bmr)


def calculate_tdee(bmr: float, days_per_week: int) -> float:
    """Calculate Total Daily Energy Expenditure from BMR and activity level."""
    multiplier = ACTIVITY_MULTIPLIERS.get(days_per_week, 1.55)
    return round(bmr * multiplier)


def calculate_target_calories(user_data: dict) -> int:
    """
    Calculate target daily calories.
    Uses user-specified target if provided, otherwise auto-calculates via BMR -> TDEE -> goal adjustment.
    """
    calorie_target = user_data.get("calorie_target")
    if calorie_target is not None:
        return int(calorie_target)

    weight = float(user_data.get("weight", 70))
    height = float(user_data.get("height", 170))
    age = int(user_data.get("age", 25))
    gender = user_data.get("gender", "male")
    days = int(user_data.get("days_per_week", 3))
    goal = user_data.get("goal", "maintenance")

    bmr = calculate_bmr(weight, height, age, gender)
    tdee = calculate_tdee(bmr, days)

    adjustment = GOAL_CALORIE_ADJUSTMENT.get(goal, 0.0)
    target = tdee * (1 + adjustment)
    return round(target)


# Category priority for goal-based food selection
_GOAL_CATEGORY_PRIORITY = {
    "muscle_gain": ["protein", "dairy", "carb", "fat", "fiber", "fruit"],
    "fat_loss": ["fiber", "protein", "fruit", "dairy", "carb", "fat"],
    "maintenance": ["protein", "carb", "fiber", "dairy", "fat", "fruit"],
}


def _select_meal_items(food_list: list, target_calories: int, goal: str) -> list:
    """
    Select food items for a single meal using greedy selection biased by goal.
    Prioritizes food categories appropriate for the user's goal.
    """
    if not food_list:
        return []

    priority = _GOAL_CATEGORY_PRIORITY.get(goal, _GOAL_CATEGORY_PRIORITY["maintenance"])

    # Score and sort foods: priority category gets lower score (selected first)
    def category_score(item):
        cat = item.get("category", "carb")
        if cat in priority:
            return priority.index(cat)
        return len(priority)

    # Shuffle first for randomness, then stable-sort by priority
    shuffled = list(food_list)
    random.shuffle(shuffled)
    shuffled.sort(key=category_score)

    selected = []
    remaining_calories = target_calories

    for item in shuffled:
        if remaining_calories <= 50:
            break
        if item["calories"] <= remaining_calories + 80:
            selected.append(item)
            remaining_calories -= item["calories"]
        if len(selected) >= 4:
            break

    # Ensure at least one item
    if not selected and food_list:
        selected.append(random.choice(food_list))

    return selected


def _get_suggested_indices(food_list: list, target_calories: int, goal: str) -> list:
    """
    Same greedy logic as _select_meal_items but returns indices into the
    original food_list instead of the items themselves.
    """
    if not food_list:
        return []

    priority = _GOAL_CATEGORY_PRIORITY.get(goal, _GOAL_CATEGORY_PRIORITY["maintenance"])

    def category_score(item):
        cat = item.get("category", "carb")
        if cat in priority:
            return priority.index(cat)
        return len(priority)

    # Build indexed list, shuffle, then stable-sort by priority
    indexed = list(enumerate(food_list))
    random.shuffle(indexed)
    indexed.sort(key=lambda pair: category_score(pair[1]))

    selected_indices = []
    remaining_calories = target_calories

    for idx, item in indexed:
        if remaining_calories <= 50:
            break
        if item["calories"] <= remaining_calories + 80:
            selected_indices.append(idx)
            remaining_calories -= item["calories"]
        if len(selected_indices) >= 4:
            break

    # Ensure at least one item
    if not selected_indices and food_list:
        selected_indices.append(random.randint(0, len(food_list) - 1))

    return sorted(selected_indices)


def _get_meal_type_for_distribution_key(key: str) -> str:
    """Map distribution keys to food database keys."""
    key_lower = key.lower()
    if "breakfast" in key_lower:
        return "breakfast"
    elif "lunch" in key_lower:
        return "lunch"
    elif "dinner" in key_lower:
        return "dinner"
    else:
        return "snacks"


def generate_diet_plan(user_data: dict) -> dict:
    """
    Generate a personalized daily diet plan.

    user_data keys:
        age (int), height (float cm), weight (float kg), gender (str),
        goal (str), days_per_week (int), food_preference (str),
        meals_per_day (int), calorie_target (int or None)

    Returns a dict with the full diet plan.
    """
    goal = user_data.get("goal", "maintenance")
    food_pref = user_data.get("food_preference", "veg")
    meals_per_day = int(user_data.get("meals_per_day", 4))
    meals_per_day = max(3, min(5, meals_per_day))

    # Select food database
    food_db = NON_VEG_FOODS if food_pref == "non-veg" else VEG_FOODS

    # Calculate target calories
    target_calories = calculate_target_calories(user_data)

    # Get meal distribution
    distribution = MEAL_DISTRIBUTION.get(meals_per_day, MEAL_DISTRIBUTION[4])

    # Build meals — return ALL options with suggested indices
    meals = {}
    suggested_total_calories = 0
    suggested_total_protein = 0
    suggested_total_carbs = 0
    suggested_total_fat = 0

    for meal_name, fraction in distribution.items():
        meal_target = round(target_calories * fraction)
        food_type = _get_meal_type_for_distribution_key(meal_name)
        available_foods = food_db.get(food_type, [])

        suggested_indices = _get_suggested_indices(available_foods, meal_target, goal)

        # Compute suggested totals from suggested items
        suggested_items = [available_foods[i] for i in suggested_indices]
        meal_cal = sum(i["calories"] for i in suggested_items)
        meal_pro = sum(i["protein_g"] for i in suggested_items)
        meal_carb = sum(i["carbs_g"] for i in suggested_items)
        meal_fat = sum(i["fat_g"] for i in suggested_items)

        meals[meal_name] = {
            "target_calories": meal_target,
            "options": available_foods,
            "suggested_indices": suggested_indices,
        }

        suggested_total_calories += meal_cal
        suggested_total_protein += meal_pro
        suggested_total_carbs += meal_carb
        suggested_total_fat += meal_fat

    # Pick a random health tip for the goal
    tips = HEALTH_TIPS.get(goal, HEALTH_TIPS["maintenance"])
    health_tip = random.choice(tips)

    return {
        "total_calories": target_calories,
        "suggested_actual_calories": suggested_total_calories,
        "suggested_protein_g": suggested_total_protein,
        "suggested_carbs_g": suggested_total_carbs,
        "suggested_fat_g": suggested_total_fat,
        "goal": goal.replace("_", " ").title(),
        "diet_preference": "Vegetarian" if food_pref == "veg" else "Non-Vegetarian",
        "meals_per_day": meals_per_day,
        "meals": meals,
        "health_tip": health_tip,
    }
