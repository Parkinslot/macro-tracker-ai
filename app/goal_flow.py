from telegram import ReplyKeyboardMarkup

from app.goal_calculator import (
    calculate_personalized_goals,
    format_goal_result,
)
from app.micro_profile import build_micro_profile, format_micro_profile
from app.profile_store import save_user_micro_profile


SEX_MENU = ReplyKeyboardMarkup(
    [
        ["hombre", "mujer"],
        ["❌ Cancelar"],
    ],
    resize_keyboard=True,
)

ACTIVITY_MENU = ReplyKeyboardMarkup(
    [
        ["sedentario", "ligero"],
        ["moderado", "alto"],
        ["muy alto"],
        ["❌ Cancelar"],
    ],
    resize_keyboard=True,
)

GYM_GOAL_MENU = ReplyKeyboardMarkup(
    [
        ["volumen", "definicion"],
        ["fuerza", "potencia"],
        ["no voy al gimnasio"],
        ["❌ Cancelar"],
    ],
    resize_keyboard=True,
)

SAVE_GOALS_MENU = ReplyKeyboardMarkup(
    [
        ["✅ Guardar objetivos"],
        ["❌ No guardar"],
        ["❌ Cancelar"],
    ],
    resize_keyboard=True,
)


def start_goal_flow(user_states, user_id):
    user_states[user_id] = {
        "mode": "goal_sex",
        "goal_data": {},
    }


def get_goal_question(mode):
    questions = {
        "goal_sex": "Primero: ¿cuál es tu sexo?",
        "goal_age": "¿Cuántos años tenés?",
        "goal_weight": "¿Cuánto pesás en kg?\nEjemplo: 78",
        "goal_height": "¿Cuánto medís en cm?\nEjemplo: 178",
        "goal_activity": (
            "¿Cuál es tu nivel de actividad?\n\n"
            "sedentario: casi no te movés\n"
            "ligero: caminás algo / entrenás poco\n"
            "moderado: entrenás 3-4 veces por semana\n"
            "alto: entrenás fuerte 5-6 veces\n"
            "muy alto: entrenamiento muy intenso o trabajo físico"
        ),
        "goal_gym": "¿Cuál es tu objetivo principal?",
    }

    return questions.get(mode, "Respondé la pregunta.")


def get_goal_keyboard(mode, menu):
    if mode == "goal_sex":
        return SEX_MENU

    if mode == "goal_activity":
        return ACTIVITY_MENU

    if mode == "goal_gym":
        return GYM_GOAL_MENU

    return menu


def parse_number(text):
    return float(text.replace(",", ".").strip())


async def handle_goal_flow(update, user_id, text, state, user_states, menu, update_goal):
    mode = state["mode"]
    data = state.get("goal_data", {})

    if text == "❌ Cancelar":
        user_states[user_id] = {"mode": "menu"}
        await update.message.reply_text("👌 Cancelado.", reply_markup=menu)
        return True

    if mode == "goal_sex":
        if text not in ["hombre", "mujer"]:
            await update.message.reply_text(
                "Elegí una opción.",
                reply_markup=SEX_MENU,
            )
            return True

        data["sex"] = text
        user_states[user_id] = {
            "mode": "goal_age",
            "goal_data": data,
        }

        await update.message.reply_text(
            get_goal_question("goal_age"),
            reply_markup=menu,
        )
        return True

    if mode == "goal_age":
        try:
            age = int(text)
        except Exception:
            await update.message.reply_text(
                "Mandame solo el número de edad. Ejemplo: 28",
                reply_markup=menu,
            )
            return True

        if age < 10 or age > 100:
            await update.message.reply_text(
                "Edad poco realista. Probá de nuevo.",
                reply_markup=menu,
            )
            return True

        data["age"] = age
        user_states[user_id] = {
            "mode": "goal_weight",
            "goal_data": data,
        }

        await update.message.reply_text(
            get_goal_question("goal_weight"),
            reply_markup=menu,
        )
        return True

    if mode == "goal_weight":
        try:
            weight = parse_number(text)
        except Exception:
            await update.message.reply_text(
                "Mandame tu peso en kg. Ejemplo: 78",
                reply_markup=menu,
            )
            return True

        if weight < 30 or weight > 250:
            await update.message.reply_text(
                "Peso poco realista. Probá de nuevo.",
                reply_markup=menu,
            )
            return True

        data["weight_kg"] = weight
        user_states[user_id] = {
            "mode": "goal_height",
            "goal_data": data,
        }

        await update.message.reply_text(
            get_goal_question("goal_height"),
            reply_markup=menu,
        )
        return True

    if mode == "goal_height":
        try:
            height = parse_number(text)
        except Exception:
            await update.message.reply_text(
                "Mandame tu altura en cm. Ejemplo: 178",
                reply_markup=menu,
            )
            return True

        if height < 120 or height > 230:
            await update.message.reply_text(
                "Altura poco realista. Probá de nuevo.",
                reply_markup=menu,
            )
            return True

        data["height_cm"] = height
        user_states[user_id] = {
            "mode": "goal_activity",
            "goal_data": data,
        }

        await update.message.reply_text(
            get_goal_question("goal_activity"),
            reply_markup=ACTIVITY_MENU,
        )
        return True

    if mode == "goal_activity":
        valid = ["sedentario", "ligero", "moderado", "alto", "muy alto"]

        if text not in valid:
            await update.message.reply_text(
                "Elegí una opción.",
                reply_markup=ACTIVITY_MENU,
            )
            return True

        data["activity"] = text
        user_states[user_id] = {
            "mode": "goal_gym",
            "goal_data": data,
        }

        await update.message.reply_text(
            get_goal_question("goal_gym"),
            reply_markup=GYM_GOAL_MENU,
        )
        return True

    if mode == "goal_gym":
        valid = [
            "volumen",
            "definicion",
            "fuerza",
            "potencia",
            "no voy al gimnasio",
        ]

        if text not in valid:
            await update.message.reply_text(
                "Elegí una opción.",
                reply_markup=GYM_GOAL_MENU,
            )
            return True

        data["gym_goal"] = text

        result = calculate_personalized_goals(data)
        micro_profile = build_micro_profile(data)

        user_states[user_id] = {
            "mode": "confirm_personalized_goals",
            "goal_data": data,
            "goal_result": result,
            "micro_profile": micro_profile,
        }

        await update.message.reply_text(
            format_goal_result(data, result)
            + "\n\n"
            + format_micro_profile(micro_profile),
            reply_markup=SAVE_GOALS_MENU,
        )
        return True

    if mode == "confirm_personalized_goals":
        result = state["goal_result"]
        micro_profile = state.get("micro_profile")

        if text == "✅ Guardar objetivos":
            update_goal(
                result["calories"],
                result["protein"],
                result["carbs"],
                result["fats"],
            )

            if micro_profile:
                save_user_micro_profile(user_id, micro_profile)

            user_states[user_id] = {"mode": "menu"}

            await update.message.reply_text(
                "✅ Objetivos personalizados guardados.",
                reply_markup=menu,
            )
            return True

        if text == "❌ No guardar":
            user_states[user_id] = {"mode": "menu"}

            await update.message.reply_text(
                "❌ No los guardé.",
                reply_markup=menu,
            )
            return True

        await update.message.reply_text(
            "Elegí una opción.",
            reply_markup=SAVE_GOALS_MENU,
        )
        return True

    return False