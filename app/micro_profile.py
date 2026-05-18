from app.micros import MICRO_GOALS


def build_micro_profile(data):
    sex = data["sex"]
    age = int(data["age"])
    activity = data["activity"]
    gym_goal = data["gym_goal"]

    goals = {
        key: value.copy()
        for key, value in MICRO_GOALS.items()
    }

    priority = []

    if sex == "hombre":
        goals["zinc_mg"]["goal"] = 15
        goals["selenium_mcg"]["goal"] = 100
        priority += ["zinc_mg", "selenium_mcg", "magnesium_mg"]

    if sex == "mujer":
        goals["magnesium_mg"]["goal"] = 400
        goals["vitamin_d_iu"]["goal"] = 2000
        priority += ["magnesium_mg", "vitamin_d_iu", "b12_mcg"]

    if age >= 40:
        goals["vitamin_d_iu"]["goal"] = 2000
        goals["b12_mcg"]["goal"] = 2.8
        priority += ["vitamin_d_iu", "b12_mcg", "magnesium_mg"]

    if activity in ["moderado", "alto", "muy alto"]:
        goals["magnesium_mg"]["goal"] = 450
        goals["potassium_mg"]["goal"] = 4000
        goals["vitamin_c_mg"]["goal"] = 150
        priority += ["magnesium_mg", "potassium_mg", "vitamin_c_mg", "b6_mg"]

    if activity == "muy alto":
        goals["potassium_mg"]["goal"] = 4500
        goals["magnesium_mg"]["goal"] = 480
        goals["vitamin_c_mg"]["goal"] = 200

    if gym_goal in ["volumen", "fuerza", "potencia"]:
        goals["zinc_mg"]["goal"] = max(goals["zinc_mg"]["goal"], 15)
        goals["omega3_g"]["goal"] = 2
        priority += ["zinc_mg", "omega3_g", "b1_mg", "b2_mg", "b3_mg"]

    if gym_goal == "definicion":
        goals["magnesium_mg"]["goal"] = 450
        goals["potassium_mg"]["goal"] = 4200
        goals["vitamin_c_mg"]["goal"] = 200
        priority += ["magnesium_mg", "potassium_mg", "vitamin_c_mg"]

    base_order = [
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

    active_keys = []

    for key in priority + base_order:
        if key in goals and key not in active_keys:
            active_keys.append(key)

    active_keys = active_keys[:12]

    return {
        "goals": goals,
        "active_keys": active_keys,
    }


def format_micro_profile(profile):
    lines = ["🧬 MICROS PERSONALIZADOS\n"]

    for key in profile["active_keys"]:
        data = profile["goals"][key]
        lines.append(f"• {data['label']}: {data['goal']}{data['unit']}")

    return "\n".join(lines)