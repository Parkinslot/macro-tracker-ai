from app.foods import FOODS
from app.micros import MICRO_GOALS, MICROS
from app.profile_store import get_user_micro_profile


UNHEALTHY_OR_PROCESSED = {
    "azucar",
    "miel",
    "dulce_de_leche",
    "mermelada",
    "chocolate",
    "helado",
    "galletitas",
    "cereal",
    "factura",
    "medialuna",
    "papas_fritas",
    "chorizo",
    "morcilla",
    "salchicha",
    "mayonesa",
    "ketchup",
}

HEALTHY_PRIORITY = {
    "pollo",
    "carne",
    "huevo",
    "atun",
    "salmon",
    "merluza",
    "arroz",
    "papa",
    "batata",
    "avena",
    "banana",
    "manzana",
    "naranja",
    "mandarina",
    "pera",
    "frutilla",
    "palta",
    "tomate",
    "lechuga",
    "cebolla",
    "zanahoria",
    "brocoli",
    "zapallo",
    "zapallito",
    "morron",
    "pepino",
    "espinaca",
    "lentejas",
    "garbanzos",
    "porotos",
    "arvejas",
    "soja",
    "almendras",
    "nueces",
    "mani",
    "chia",
    "lino",
    "girasol",
    "aceite_oliva",
    "leche",
    "yogur",
    "yogur_griego",
    "queso",
    "ricota",
}


def get_active_micro_goals(user_id=None):
    if user_id:
        profile = get_user_micro_profile(user_id)

        if profile:
            return profile["micro_goals"], profile["active_micro_keys"]

    return MICRO_GOALS, list(MICRO_GOALS.keys())


def get_food_portion(food_name, food_data):
    if food_data.get("unit_mode"):
        return food_data.get("grams_per_unit", 100)

    if food_name in ["aceite", "aceite_oliva", "chia", "lino", "girasol", "almendras", "nueces", "mani"]:
        return 30

    return 100


def food_score(food_name, food_data, totals, goal, micro_goals, active_micro_keys):
    if food_name in UNHEALTHY_OR_PROCESSED:
        return -999

    if food_name not in HEALTHY_PRIORITY:
        return -50

    macros = food_data["per_100g"]
    micros = MICROS.get(food_name, {})

    score = 0

    missing_protein = max(goal.protein - totals["protein"], 0)
    missing_carbs = max(goal.carbs - totals["carbs"], 0)
    missing_fats = max(goal.fats - totals["fats"], 0)
    missing_calories = max(goal.calories - totals["calories"], 0)

    if missing_protein > 20:
        score += macros.get("protein", 0) * 4

    if missing_carbs > 40:
        score += macros.get("carbs", 0) * 1.5

    if missing_fats > 15:
        score += macros.get("fats", 0) * 1.2

    if missing_calories < 300 and macros.get("calories", 0) > 250:
        score -= 40

    for key in active_micro_keys:
        current = totals.get(key, 0)
        target = micro_goals[key]["goal"]

        if target <= 0:
            continue

        percent = current / target

        if percent < 0.7:
            score += micros.get(key, 0) * 3

    if food_name in ["espinaca", "brocoli", "zanahoria", "tomate", "lechuga", "zapallo", "zapallito", "morron"]:
        score += 25

    if food_name in ["avena", "lentejas", "garbanzos", "porotos", "papa", "batata", "arroz"]:
        score += 20

    if food_name in ["pollo", "huevo", "atun", "salmon", "carne"]:
        score += 20

    return score


def describe_reason(food_name, totals, goal, micro_goals, active_micro_keys):
    reasons = []

    macros = FOODS[food_name]["per_100g"]
    micros = MICROS.get(food_name, {})

    if goal.protein - totals["protein"] > 20 and macros.get("protein", 0) >= 10:
        reasons.append("proteína")

    if goal.carbs - totals["carbs"] > 40 and macros.get("carbs", 0) >= 15:
        reasons.append("carbohidratos limpios")

    if goal.fats - totals["fats"] > 15 and macros.get("fats", 0) >= 8:
        reasons.append("grasas saludables")

    for key in active_micro_keys:
        target = micro_goals[key]["goal"]
        current = totals.get(key, 0)

        if target > 0 and current / target < 0.7 and micros.get(key, 0) > 0:
            reasons.append(micro_goals[key]["label"])

    if not reasons:
        return "balance general"

    return ", ".join(reasons[:3])


def build_recommendations(totals, goal, user_id=None):
    micro_goals, active_micro_keys = get_active_micro_goals(user_id)

    scored = []

    for food_name, food_data in FOODS.items():
        score = food_score(food_name, food_data, totals, goal, micro_goals, active_micro_keys)

        if score > 0:
            scored.append((food_name, score))

    scored.sort(key=lambda x: x[1], reverse=True)

    if not scored:
        return (
            "🍽️ COMIDAS RECOMENDADAS PARA HOY\n\n"
            "✅ Vas bastante equilibrado. Si querés sumar algo, priorizá comida real: proteína magra, verduras y carbohidratos simples de buena calidad."
        )

    lines = ["🍽️ COMIDAS RECOMENDADAS PARA HOY\n"]

    for food_name, score in scored[:8]:
        food_data = FOODS[food_name]
        portion = get_food_portion(food_name, food_data)
        reason = describe_reason(food_name, totals, goal, micro_goals, active_micro_keys)

        if food_data.get("unit_mode"):
            unit_label = food_data.get("unit_label", food_name)
            lines.append(f"→ {unit_label}: 1 unidad aprox. ({portion}g) — ayuda con {reason}")
        else:
            lines.append(f"→ {food_name}: {portion}g aprox. — ayuda con {reason}")

    lines.append(
        "\n🧠 Prioridad general:\n"
        "1. Cubrir proteína.\n"
        "2. Completar potasio, magnesio y vitaminas activas.\n"
        "3. Usar carbohidratos de comida real: arroz, papa, batata, avena, frutas.\n"
        "4. Evitar subir macros con azúcar, galletitas o ultraprocesados."
    )

    return "\n".join(lines)