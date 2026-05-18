from datetime import datetime

from app.database import SessionLocal
from app.models import Meal, MacroGoal


MICRO_KEYS = [
    "magnesium_mg",
    "zinc_mg",
    "vitamin_d_iu",
    "omega3_g",
    "vitamin_c_mg",
    "potassium_mg",
    "selenium_mcg",
    "b1_mg",
    "b2_mg",
    "b3_mg",
    "b6_mg",
    "b12_mcg",
]


def get_or_create_goal():
    db = SessionLocal()
    goal = db.query(MacroGoal).first()

    if not goal:
        goal = MacroGoal()
        db.add(goal)
        db.commit()
        db.refresh(goal)

    db.close()
    return goal


def update_goal(calories, protein, carbs, fats):
    db = SessionLocal()
    goal = db.query(MacroGoal).first()

    if not goal:
        goal = MacroGoal()
        db.add(goal)

    goal.calories = calories
    goal.protein = protein
    goal.carbs = carbs
    goal.fats = fats

    db.commit()
    db.refresh(goal)
    db.close()

    return goal


def create_meal(data):
    db = SessionLocal()

    meal_data = {
        "meal_type": data.get("meal_type", "comida"),
        "description": data.get("description", "sin detalle"),
        "calories": data.get("calories", 0),
        "protein": data.get("protein", 0),
        "carbs": data.get("carbs", 0),
        "fats": data.get("fats", 0),
    }

    for key in MICRO_KEYS:
        meal_data[key] = data.get(key, 0)

    meal = Meal(**meal_data)

    db.add(meal)
    db.commit()
    db.refresh(meal)
    db.close()

    return meal


def get_today_meals():
    db = SessionLocal()
    today = datetime.now().date()

    meals = db.query(Meal).order_by(Meal.created_at.desc()).all()

    result = [
        meal for meal in meals
        if meal.created_at.date() == today
    ]

    db.close()
    return result


def get_totals_today():
    meals = get_today_meals()

    totals = {
        "calories": 0,
        "protein": 0,
        "carbs": 0,
        "fats": 0,
    }

    for key in MICRO_KEYS:
        totals[key] = 0

    for meal in meals:
        totals["calories"] += meal.calories or 0
        totals["protein"] += meal.protein or 0
        totals["carbs"] += meal.carbs or 0
        totals["fats"] += meal.fats or 0

        for key in MICRO_KEYS:
            totals[key] += getattr(meal, key, 0) or 0

    return totals


def delete_meal(meal_id):
    db = SessionLocal()

    meal = db.query(Meal).filter(Meal.id == meal_id).first()

    if not meal:
        db.close()
        return None

    db.delete(meal)
    db.commit()
    db.close()

    return meal


def delete_all_today_meals():
    db = SessionLocal()
    today = datetime.now().date()

    meals = db.query(Meal).all()

    count = 0

    for meal in meals:
        if meal.created_at.date() == today:
            db.delete(meal)
            count += 1

    db.commit()
    db.close()

    return count