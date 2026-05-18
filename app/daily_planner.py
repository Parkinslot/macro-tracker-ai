import json
import random
from datetime import date, timedelta
from pathlib import Path

from app.foods import FOODS
from app.micros import MICROS
from app.profile_store import get_user_micro_profile


PLAN_HISTORY_FILE = Path("meal_plan_history.json")


MEAL_TEMPLATES = {
    "desayuno": [
        [("pan", 80), ("palta", 60), ("huevo", 100), ("queso_crema", 25)],
        [("huevo", 100), ("pan", 90), ("tomate", 100)],
        [("avena", 70), ("leche", 250), ("banana", 120)],
        [("yogur", 220), ("avena", 60), ("frutilla", 150)],
        [("yogur_griego", 200), ("banana", 120), ("almendras", 25)],
        [("leche", 250), ("avena", 60), ("manzana", 180)],
        [("pan", 80), ("queso", 40), ("huevo", 50), ("tomate", 100)],
        [("huevo", 150), ("palta", 60), ("pan", 70)],
        [("yogur", 200), ("nueces", 25), ("banana", 120)],
        [("avena", 60), ("yogur_griego", 180), ("frutilla", 150)],
        [("pan", 70), ("manteca", 10), ("huevo", 100), ("naranja", 130)],
        [("leche", 250), ("banana", 120), ("mani", 25)],
    ],

    "almuerzo": [
        [("pollo", 180), ("arroz", 200), ("brocoli", 150)],
        [("pollo", 180), ("fideos", 200), ("zanahoria", 120)],
        [("pollo", 180), ("papa", 250), ("ensalada", 1)],
        [("pollo", 180), ("batata", 250), ("espinaca", 120)],
        [("carne", 180), ("arroz", 180), ("tomate", 150)],
        [("carne", 180), ("papa", 250), ("ensalada", 1)],
        [("carne", 170), ("fideos", 180), ("tomate", 150)],
        [("carne", 180), ("batata", 250), ("morron", 120)],
        [("milanesa", 170), ("fideos", 180), ("brocoli", 150)],
        [("milanesa", 160), ("papa", 230), ("ensalada", 1)],
        [("atun", 150), ("arroz", 180), ("tomate", 150)],
        [("atun", 150), ("fideos", 180), ("zanahoria", 120)],
        [("lentejas", 240), ("huevo", 50), ("tomate", 150)],
        [("garbanzos", 220), ("arroz", 150), ("espinaca", 120)],
        [("porotos", 220), ("arroz", 160), ("tomate", 150)],
        [("pavo", 180), ("papa", 250), ("brocoli", 150)],
        [("salmon", 160), ("arroz", 160), ("espinaca", 120)],
        [("merluza", 220), ("papa", 250), ("zanahoria", 120)],
        [("pollo", 170), ("pan", 100), ("palta", 60), ("lechuga", 60), ("tomate", 120)],
        [("carne", 170), ("pan", 100), ("palta", 60), ("lechuga", 60), ("tomate", 120)],
    ],

    "merienda": [
        [("yogur", 220), ("avena", 50), ("frutilla", 150)],
        [("yogur_griego", 200), ("almendras", 30), ("manzana", 180)],
        [("leche", 250), ("avena", 60), ("banana", 120)],
        [("pan", 80), ("queso_crema", 30), ("huevo", 50)],
        [("banana", 120), ("mani", 30), ("yogur", 180)],
        [("manzana", 180), ("nueces", 25), ("yogur_griego", 180)],
        [("pan", 80), ("palta", 50), ("huevo", 50)],
        [("avena", 50), ("leche", 250), ("almendras", 20)],
        [("frutilla", 180), ("yogur", 200), ("chia", 15)],
        [("pera", 180), ("queso", 40), ("pan", 60)],
        [("naranja", 130), ("almendras", 30), ("yogur", 200)],
        [("banana", 120), ("avena", 50), ("leche", 200)],
    ],

    "cena": [
        [("carne", 180), ("ensalada", 1), ("batata", 220)],
        [("carne", 170), ("fideos", 170), ("tomate", 150)],
        [("carne", 180), ("papa", 230), ("brocoli", 150)],
        [("pollo", 180), ("fideos", 180), ("zanahoria", 120)],
        [("pollo", 180), ("arroz", 170), ("espinaca", 120)],
        [("pollo", 180), ("zapallo", 250), ("ensalada", 1)],
        [("milanesa", 160), ("fideos", 170), ("tomate", 150)],
        [("milanesa", 150), ("papa", 220), ("ensalada", 1)],
        [("salmon", 170), ("papa", 230), ("brocoli", 150)],
        [("merluza", 220), ("arroz", 170), ("zanahoria", 120)],
        [("atun", 150), ("fideos", 170), ("tomate", 150)],
        [("huevo", 100), ("arroz", 180), ("espinaca", 120)],
        [("huevo", 150), ("papa", 220), ("tomate", 150)],
        [("lentejas", 230), ("arroz", 140), ("zanahoria", 120)],
        [("garbanzos", 220), ("ensalada", 1), ("palta", 60)],
        [("porotos", 220), ("arroz", 150), ("tomate", 150)],
        [("pavo", 180), ("batata", 230), ("brocoli", 150)],
        [("cerdo", 160), ("papa", 230), ("ensalada", 1)],
        [("pollo", 170), ("pan", 90), ("palta", 60), ("tomate", 120), ("lechuga", 60)],
        [("carne", 170), ("pan", 90), ("palta", 60), ("tomate", 120), ("lechuga", 60)],
    ],
}


ALIAS_FOODS = {
    "ensalada": [
        ("lechuga", 80),
        ("tomate", 120),
        ("cebolla", 40),
    ],
}


ULTRA_PROCESSED_LIMIT = {
    "milanesa": 1,
    "factura": 0,
    "medialuna": 0,
    "galletitas": 0,
    "azucar": 0,
    "helado": 0,
    "papas_fritas": 0,
    "chorizo": 0,
    "morcilla": 0,
    "salchicha": 0,
}


def load_history():
    if not PLAN_HISTORY_FILE.exists():
        return {}

    try:
        with open(PLAN_HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except Exception:
        return {}


def save_history(history):
    with open(PLAN_HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4, ensure_ascii=False)


def expand_items(items):
    expanded = []

    for food_name, grams in items:
        if food_name in ALIAS_FOODS:
            expanded.extend(ALIAS_FOODS[food_name])
        else:
            expanded.append((food_name, grams))

    return expanded


def calculate_item(food_name, grams):
    if food_name not in FOODS:
        return None

    macros = FOODS[food_name]["per_100g"]
    micros = MICROS.get(food_name, {})

    multiplier = grams / 100

    result = {
        "calories": macros.get("calories", 0) * multiplier,
        "protein": macros.get("protein", 0) * multiplier,
        "carbs": macros.get("carbs", 0) * multiplier,
        "fats": macros.get("fats", 0) * multiplier,
    }

    for key, value in micros.items():
        result[key] = value * multiplier

    return result


def calculate_meal(items):
    totals = {
        "calories": 0,
        "protein": 0,
        "carbs": 0,
        "fats": 0,
    }

    for food_name, grams in expand_items(items):
        item = calculate_item(food_name, grams)

        if not item:
            continue

        for key, value in item.items():
            totals[key] = totals.get(key, 0) + value

    return totals


def add_totals(a, b):
    result = dict(a)

    for key, value in b.items():
        result[key] = result.get(key, 0) + value

    return result


def get_micro_targets(user_id):
    profile = get_user_micro_profile(user_id)

    if profile:
        return profile["micro_goals"], profile["active_micro_keys"]

    return {}, []


def get_history_foods(user_id, days=5):
    history = load_history()
    user_history = history.get(str(user_id), {})

    foods = set()

    for i in range(1, days + 1):
        day_key = str(date.today() - timedelta(days=i))
        foods.update(user_history.get(day_key, []))

    return foods


def get_used_foods(plan):
    foods = set()

    for meal in plan.values():
        for food_name, grams in expand_items(meal["items"]):
            foods.add(food_name)

    return foods


def count_food(plan, target_food):
    count = 0

    for meal in plan.values():
        for food_name, grams in expand_items(meal["items"]):
            if food_name == target_food:
                count += 1

    return count


def scale_template(items, factor):
    scaled = []

    for food_name, grams in items:
        if food_name == "ensalada":
            scaled.append((food_name, grams))
            continue

        new_grams = grams * factor

        if food_name == "huevo":
            new_grams = round(new_grams / 50) * 50
            new_grams = max(new_grams, 50)

        scaled.append((food_name, round(new_grams)))

    return scaled


def adjust_plan_to_targets(plan, totals_today, macro_goal):
    combined_plan_totals = calculate_plan_totals(plan)

    remaining = {
        "calories": macro_goal.calories - totals_today.get("calories", 0) - combined_plan_totals.get("calories", 0),
        "protein": macro_goal.protein - totals_today.get("protein", 0) - combined_plan_totals.get("protein", 0),
        "carbs": macro_goal.carbs - totals_today.get("carbs", 0) - combined_plan_totals.get("carbs", 0),
        "fats": macro_goal.fats - totals_today.get("fats", 0) - combined_plan_totals.get("fats", 0),
    }

    addons = []

    if remaining["protein"] > 25:
        addons.append(("pollo", 100))
    elif remaining["protein"] > 15:
        addons.append(("huevo", 50))

    if remaining["carbs"] > 60:
        addons.append(("arroz", 120))
    elif remaining["carbs"] > 35:
        addons.append(("papa", 150))
    elif remaining["carbs"] > 20:
        addons.append(("banana", 120))

    if remaining["fats"] > 20:
        addons.append(("palta", 70))
    elif remaining["fats"] > 10:
        addons.append(("almendras", 25))

    if addons:
        meal_name = random.choice(["almuerzo", "cena", "merienda"])
        plan[meal_name]["items"].extend(addons)
        plan[meal_name]["totals"] = calculate_meal(plan[meal_name]["items"])

    return plan


def calculate_plan_totals(plan):
    totals = {
        "calories": 0,
        "protein": 0,
        "carbs": 0,
        "fats": 0,
    }

    for meal in plan.values():
        totals = add_totals(totals, meal["totals"])

    return totals


def plan_score(plan, totals_today, macro_goal, micro_goals, active_micro_keys, user_id):
    day_totals = calculate_plan_totals(plan)
    combined = add_totals(totals_today, day_totals)

    score = 0

    macro_targets = {
        "calories": macro_goal.calories,
        "protein": macro_goal.protein,
        "carbs": macro_goal.carbs,
        "fats": macro_goal.fats,
    }

    macro_weights = {
        "calories": 0.06,
        "protein": 1.8,
        "carbs": 0.7,
        "fats": 1.1,
    }

    for key, target in macro_targets.items():
        current = combined.get(key, 0)
        diff = abs(current - target)

        score -= diff * macro_weights[key]

        if current < target:
            score -= diff * macro_weights[key] * 0.35

        if current > target * 1.12:
            score -= diff * macro_weights[key] * 0.75

    for key in active_micro_keys:
        target = micro_goals.get(key, {}).get("goal", 0)

        if not target:
            continue

        current = combined.get(key, 0)
        percent = current / target

        if percent < 0.8:
            score -= (0.8 - percent) * 120
        elif 0.8 <= percent <= 1.5:
            score += 15
        else:
            score -= (percent - 1.5) * 25

    recent_foods = get_history_foods(user_id, days=5)
    used = get_used_foods(plan)

    score -= len(used & recent_foods) * 18

    # Penalizar milanesa repetida o diaria.
    if count_food(plan, "milanesa") > ULTRA_PROCESSED_LIMIT["milanesa"]:
        score -= 100

    if "milanesa" in recent_foods and "milanesa" in used:
        score -= 80

    # Premiar variedad de proteínas.
    protein_sources = used & {
        "pollo", "carne", "huevo", "atun", "salmon",
        "merluza", "lentejas", "garbanzos", "porotos", "pavo"
    }
    score += min(len(protein_sources), 4) * 18

    # Premiar verduras.
    veggies = used & {
        "lechuga", "tomate", "cebolla", "brocoli", "zanahoria",
        "espinaca", "morron", "zapallo", "zapallito", "pepino"
    }
    score += min(len(veggies), 6) * 10

    # Premiar incluir huevos algunas veces, pero no en exceso.
    huevo_count = count_food(plan, "huevo")
    if 1 <= huevo_count <= 2:
        score += 20
    elif huevo_count > 2:
        score -= 20

    # Premiar pasta/fideos algunas veces, pero no todos los días.
    if "fideos" in used and "fideos" not in recent_foods:
        score += 18
    elif "fideos" in used and "fideos" in recent_foods:
        score -= 25

    score += random.uniform(0, 12)

    return score, day_totals, combined


def generate_candidate_plan():
    plan = {}

    for meal_name, templates in MEAL_TEMPLATES.items():
        template = random.choice(templates)
        factor = random.choice([0.75, 0.85, 0.95, 1.0, 1.05, 1.15, 1.25])

        items = scale_template(template, factor)
        totals = calculate_meal(items)

        plan[meal_name] = {
            "items": items,
            "totals": totals,
        }

    return plan


def optimize_plan(totals_today, macro_goal, user_id, attempts=2500):
    micro_goals, active_micro_keys = get_micro_targets(user_id)

    best_plan = None
    best_score = -10**9
    best_day_totals = None
    best_combined = None

    for _ in range(attempts):
        plan = generate_candidate_plan()
        plan = adjust_plan_to_targets(plan, totals_today, macro_goal)

        score, day_totals, combined = plan_score(
            plan,
            totals_today,
            macro_goal,
            micro_goals,
            active_micro_keys,
            user_id,
        )

        if score > best_score:
            best_score = score
            best_plan = plan
            best_day_totals = day_totals
            best_combined = combined

    return best_plan, best_day_totals, best_combined


def format_food_name(food_name):
    return food_name.replace("_", " ")


def format_item(food_name, grams):
    if food_name == "huevo":
        units = round(grams / 50)
        return f"{units} huevo{'s' if units > 1 else ''} ({grams:.0f}g aprox.)"

    return f"{format_food_name(food_name)}: {grams:.0f}g"


def format_meal(meal_name, meal_data):
    lines = [f"🍽️ {meal_name.upper()}"]

    for food_name, grams in expand_items(meal_data["items"]):
        lines.append(f"• {format_item(food_name, grams)}")

    totals = meal_data["totals"]

    lines.append(
        f"≈ {totals['calories']:.0f} kcal | "
        f"{totals['protein']:.0f}p | "
        f"{totals['carbs']:.0f}c | "
        f"{totals['fats']:.0f}g"
    )

    return "\n".join(lines)


def save_today_plan_history(user_id, plan):
    history = load_history()
    today = str(date.today())

    history.setdefault(str(user_id), {})
    history[str(user_id)][today] = list(get_used_foods(plan))

    save_history(history)


def build_daily_meal_plan(totals_today, macro_goal, user_id):
    plan, day_totals, combined = optimize_plan(totals_today, macro_goal, user_id)

    save_today_plan_history(user_id, plan)

    msg = (
        "🍽️ PLAN DE COMIDAS RECOMENDADO PARA HOY\n\n"
        "Armado para acercarse lo máximo posible a tus macros y micros, variando comidas y evitando repetir siempre lo mismo.\n\n"
    )

    for meal_name in ["desayuno", "almuerzo", "merienda", "cena"]:
        msg += format_meal(meal_name, plan[meal_name])
        msg += "\n\n"

    msg += (
        "📊 TOTAL APROX DEL PLAN\n"
        f"🔥 {day_totals['calories']:.0f} kcal\n"
        f"🥩 {day_totals['protein']:.0f}g proteína\n"
        f"🍚 {day_totals['carbs']:.0f}g carbs\n"
        f"🥑 {day_totals['fats']:.0f}g grasas\n\n"
        "📌 CON LO QUE YA CARGASTE HOY QUEDARÍAS EN\n"
        f"🔥 {combined['calories']:.0f} / {macro_goal.calories:.0f} kcal\n"
        f"🥩 {combined['protein']:.0f} / {macro_goal.protein:.0f}g proteína\n"
        f"🍚 {combined['carbs']:.0f} / {macro_goal.carbs:.0f}g carbs\n"
        f"🥑 {combined['fats']:.0f} / {macro_goal.fats:.0f}g grasas\n\n"
        "🧠 Criterio:\n"
        "• prueba miles de combinaciones\n"
        "• ajusta porciones automáticamente\n"
        "• usa huevo y pastas, pero no siempre\n"
        "• penaliza repetir lo de días anteriores\n"
        "• prioriza proteína, verduras y micronutrientes activos"
    )

    return msg