from app.foods import FOODS
from app.micros import calculate_micros


def find_food(query: str):
    q = query.lower().strip()

    for name, food in FOODS.items():
        aliases = food.get("aliases", [])

        if q == name or q in aliases:
            return name, food

    return None, None


def calculate_macros(query: str, grams: float = None, units: int = None):
    name, food = find_food(query)

    if not food:
        return None

    if food.get("unit_mode") and units is not None:
        grams = units * food.get("grams_per_unit", 100)

    if grams is None:
        return None

    per_100g = food["per_100g"]
    multiplier = grams / 100

    micros = calculate_micros(name, grams)

    return {
        "description": f"{grams:.0f}g {name}",
        "food_name": name,
        "grams": grams,

        "calories": per_100g["calories"] * multiplier,
        "protein": per_100g["protein"] * multiplier,
        "carbs": per_100g["carbs"] * multiplier,
        "fats": per_100g["fats"] * multiplier,

        "magnesium_mg": micros.get("magnesium_mg", 0),
        "zinc_mg": micros.get("zinc_mg", 0),
        "vitamin_d_iu": micros.get("vitamin_d_iu", 0),
        "omega3_g": micros.get("omega3_g", 0),
        "vitamin_c_mg": micros.get("vitamin_c_mg", 0),
        "potassium_mg": micros.get("potassium_mg", 0),
        "selenium_mcg": micros.get("selenium_mcg", 0),
        "b1_mg": micros.get("b1_mg", 0),
        "b2_mg": micros.get("b2_mg", 0),
        "b3_mg": micros.get("b3_mg", 0),
        "b6_mg": micros.get("b6_mg", 0),
        "b12_mcg": micros.get("b12_mcg", 0),
    }


def is_unit_food(query: str):
    _, food = find_food(query)

    if not food:
        return False

    return food.get("unit_mode", False)


def get_unit_label(query: str):
    name, food = find_food(query)

    if not food:
        return "unidad"

    return food.get("unit_label", name)