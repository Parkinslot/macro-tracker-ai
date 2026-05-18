def calculate_bmr(sex, weight_kg, height_cm, age):
    """
    Mifflin-St Jeor:
    Hombre: 10W + 6.25H - 5A + 5
    Mujer:  10W + 6.25H - 5A - 161
    """

    if sex == "hombre":
        return (10 * weight_kg) + (6.25 * height_cm) - (5 * age) + 5

    return (10 * weight_kg) + (6.25 * height_cm) - (5 * age) - 161


ACTIVITY_FACTORS = {
    "sedentario": 1.2,
    "ligero": 1.375,
    "moderado": 1.55,
    "alto": 1.725,
    "muy alto": 1.9,
}


GOAL_CONFIG = {
    "volumen": {
        "calorie_multiplier": 1.10,
        "protein_g_per_kg": 2.0,
        "fat_g_per_kg": 0.9,
    },
    "definicion": {
        "calorie_multiplier": 0.85,
        "protein_g_per_kg": 2.2,
        "fat_g_per_kg": 0.8,
    },
    "fuerza": {
        "calorie_multiplier": 1.05,
        "protein_g_per_kg": 2.0,
        "fat_g_per_kg": 0.9,
    },
    "potencia": {
        "calorie_multiplier": 1.05,
        "protein_g_per_kg": 1.8,
        "fat_g_per_kg": 0.9,
    },
    "no voy al gimnasio": {
        "calorie_multiplier": 1.00,
        "protein_g_per_kg": 1.6,
        "fat_g_per_kg": 0.8,
    },
}


def calculate_personalized_goals(data):
    sex = data["sex"]
    age = int(data["age"])
    weight_kg = float(data["weight_kg"])
    height_cm = float(data["height_cm"])
    activity = data["activity"]
    gym_goal = data["gym_goal"]

    bmr = calculate_bmr(sex, weight_kg, height_cm, age)
    tdee = bmr * ACTIVITY_FACTORS[activity]

    config = GOAL_CONFIG[gym_goal]

    calories = tdee * config["calorie_multiplier"]

    protein = weight_kg * config["protein_g_per_kg"]
    fats = weight_kg * config["fat_g_per_kg"]

    protein_calories = protein * 4
    fat_calories = fats * 9

    carbs = (calories - protein_calories - fat_calories) / 4

    if carbs < 0:
        carbs = 0

    return {
        "bmr": round(bmr),
        "tdee": round(tdee),
        "calories": round(calories),
        "protein": round(protein),
        "carbs": round(carbs),
        "fats": round(fats),
    }


def format_goal_result(data, result):
    return (
        "🎯 OBJETIVOS PERSONALIZADOS\n\n"
        f"Sexo: {data['sex']}\n"
        f"Edad: {data['age']}\n"
        f"Peso: {data['weight_kg']} kg\n"
        f"Altura: {data['height_cm']} cm\n"
        f"Actividad: {data['activity']}\n"
        f"Objetivo: {data['gym_goal']}\n\n"
        f"🔥 BMR estimado: {result['bmr']} kcal\n"
        f"⚡ TDEE estimado: {result['tdee']} kcal\n\n"
        f"✅ Objetivo diario:\n"
        f"🔥 Calorías: {result['calories']}\n"
        f"🥩 Proteína: {result['protein']}g\n"
        f"🍚 Carbs: {result['carbs']}g\n"
        f"🥑 Grasas: {result['fats']}g\n\n"
        "¿Querés guardar estos objetivos?"
    )