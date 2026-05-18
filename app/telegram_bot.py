import asyncio
from app.daily_planner import build_daily_meal_plan
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

from app.config import TELEGRAM_TOKEN
from app.parser import parse_macros
from app.usda import calculate_macros, is_unit_food
from app.micros import MICRO_GOALS
from app.profile_store import get_user_micro_profile
from app.recommendations import build_recommendations
from app.goal_flow import (
    start_goal_flow,
    handle_goal_flow,
    get_goal_question,
    get_goal_keyboard,
)
from app.services import (
    create_meal,
    delete_meal,
    delete_all_today_meals,
    get_or_create_goal,
    get_today_meals,
    get_totals_today,
    update_goal,
)


FOODS = {
    "🥩 Carne": "carne",
    "🍗 Pechuga": "pollo",
    "🍝 Fideos": "fideos",
    "🍚 Arroz": "arroz",
    "🍞 Pan": "pan",
    "🥔 Papa": "papa",
    "🥚 Huevo": "huevo",
    "🥦 Verduras": "verduras",
}


MENU = ReplyKeyboardMarkup(
    [
        ["➕ Cargar comida"],
        ["📊 Resumen de hoy", "📋 Ver comidas"],
        ["🍽️ Comidas recomendadas"],
        ["🎯 Objetivos", "🗑️ Eliminar"],
        ["❌ Cancelar"],
    ],
    resize_keyboard=True,
)

MEAL_TYPE_MENU = ReplyKeyboardMarkup(
    [
        ["🍳 Desayuno", "🍗 Almuerzo"],
        ["☕ Merienda", "🍽️ Cena"],
        ["🍪 Snack"],
        ["❌ Cancelar"],
    ],
    resize_keyboard=True,
)

FOOD_MENU = ReplyKeyboardMarkup(
    [
        ["🥩 Carne", "🍗 Pechuga"],
        ["🍝 Fideos", "🍚 Arroz"],
        ["🍞 Pan", "🥔 Papa"],
        ["🥚 Huevo", "🥦 Verduras"],
        ["🔎 Buscar alimento"],
        ["✍️ Manual macros"],
        ["❌ Cancelar"],
    ],
    resize_keyboard=True,
)

GRAMS_MENU = ReplyKeyboardMarkup(
    [
        ["50g", "100g", "150g"],
        ["200g", "250g", "300g"],
        ["✍️ Gramos manual"],
        ["❌ Cancelar"],
    ],
    resize_keyboard=True,
)

UNITS_MENU = ReplyKeyboardMarkup(
    [
        ["1", "2", "3", "4"],
        ["✍️ Unidades manual"],
        ["❌ Cancelar"],
    ],
    resize_keyboard=True,
)

ADD_MORE_MENU = ReplyKeyboardMarkup(
    [
        ["➕ Agregar otro alimento"],
        ["✅ Terminar comida"],
        ["❌ Cancelar"],
    ],
    resize_keyboard=True,
)

CONFIRM_MENU = ReplyKeyboardMarkup(
    [
        ["✅ Guardar", "❌ No guardar"],
        ["❌ Cancelar"],
    ],
    resize_keyboard=True,
)

GOAL_MENU = ReplyKeyboardMarkup(
    [
        ["✏️ Editar objetivos"],
        ["❌ Cancelar"],
    ],
    resize_keyboard=True,
)

CONFIRM_DELETE_ALL_MENU = ReplyKeyboardMarkup(
    [
        ["✅ Sí, eliminar todo"],
        ["❌ No eliminar"],
        ["❌ Cancelar"],
    ],
    resize_keyboard=True,
)


user_states = {}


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


def fmt(value):
    return f"{value:.0f}"


def empty_current_meal(meal_type):
    data = {
        "meal_type": meal_type,
        "items": [],
        "description": "",
        "calories": 0,
        "protein": 0,
        "carbs": 0,
        "fats": 0,
    }

    for key in MICRO_KEYS:
        data[key] = 0

    return data


def add_item_to_current_meal(current, item):
    current["items"].append(item["description"])
    current["description"] = " + ".join(current["items"])

    for key in ["calories", "protein", "carbs", "fats"] + MICRO_KEYS:
        current[key] = current.get(key, 0) + item.get(key, 0)

    return current


def format_meal(meal):
    return (
        f"{meal.id} | {meal.meal_type} | {meal.description} | "
        f"{fmt(meal.calories)} cal | "
        f"{fmt(meal.protein)}p | "
        f"{fmt(meal.carbs)}c | "
        f"{fmt(meal.fats)}g"
    )


def format_current_meal(data):
    return (
        f"🍽️ Tipo: {data['meal_type']}\n"
        f"📝 Alimentos: {data['description'] or '-'}\n"
        f"🔥 Calorías: {fmt(data['calories'])}\n"
        f"🥩 Proteína: {fmt(data['protein'])}g\n"
        f"🍚 Carbs: {fmt(data['carbs'])}g\n"
        f"🥑 Grasas: {fmt(data['fats'])}g"
    )


def diff_line(label, current, goal, unit=""):
    diff = goal - current

    if diff > 0:
        return f"{label}: {fmt(current)} / {fmt(goal)}{unit} → faltan {fmt(diff)}{unit}"

    if diff < 0:
        return f"{label}: {fmt(current)} / {fmt(goal)}{unit} → te pasaste {fmt(abs(diff))}{unit}"

    return f"{label}: {fmt(current)} / {fmt(goal)}{unit} → justo"


def format_micro_value(value, unit):
    if unit in ["mcg", "UI"]:
        return f"{value:.0f}{unit}"

    return f"{value:.1f}{unit}"


def micro_line(key, current, goal_data):
    label = goal_data["label"]
    goal = goal_data["goal"]
    unit = goal_data["unit"]

    percent = (current / goal) * 100 if goal else 0

    if percent >= 100:
        status = "✅ cubierto"
    else:
        status = f"faltan {100 - percent:.0f}%"

    return (
        f"{label}: "
        f"{format_micro_value(current, unit)} / "
        f"{format_micro_value(goal, unit)} "
        f"→ {percent:.0f}% ({status})"
    )


def get_micro_targets_for_user(user_id):
    profile = get_user_micro_profile(user_id)

    if profile:
        return profile["micro_goals"], profile["active_micro_keys"]

    return MICRO_GOALS, list(MICRO_GOALS.keys())


def summary_text(user_id):
    goal = get_or_create_goal()
    totals = get_totals_today()
    micro_goals, active_micro_keys = get_micro_targets_for_user(user_id)

    msg = (
        "📊 RESUMEN DE HOY\n\n"
        "🍽️ MACROS\n"
        f"{diff_line('Calorías', totals['calories'], goal.calories)}\n"
        f"{diff_line('Proteína', totals['protein'], goal.protein, 'g')}\n"
        f"{diff_line('Carbs', totals['carbs'], goal.carbs, 'g')}\n"
        f"{diff_line('Grasas', totals['fats'], goal.fats, 'g')}\n\n"
        "🧬 MICRONUTRIENTES\n"
    )

    for key in active_micro_keys:
        if key in micro_goals:
            msg += micro_line(key, totals.get(key, 0), micro_goals[key]) + "\n"

    return msg


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_states[update.effective_user.id] = {"mode": "menu"}

    await update.message.reply_text(
        "👋 Macro Tracker\n\n"
        "Cargás alimentos por gramos o unidades y yo calculo macros + micros.",
        reply_markup=MENU,
    )


async def confirm_meal(update, user_id, data):
    user_states[user_id] = {
        "mode": "confirming_meal",
        "data": data,
    }

    await update.message.reply_text(
        "🧠 Entendí esta comida:\n\n"
        f"{format_current_meal(data)}\n\n"
        "¿Guardar?",
        reply_markup=CONFIRM_MENU,
    )


async def add_food_by_query(update, user_id, query, grams=None, units=None):
    item = calculate_macros(query, grams=grams, units=units)

    if not item:
        await update.message.reply_text(
            "⚠️ No encontré ese alimento en tu base.\n\n"
            "Probá con otro nombre o agregalo a foods.py.",
            reply_markup=FOOD_MENU,
        )
        user_states[user_id]["mode"] = "choosing_food"
        return

    current = add_item_to_current_meal(user_states[user_id]["current_meal"], item)

    user_states[user_id] = {
        "mode": "add_more",
        "current_meal": current,
    }

    await update.message.reply_text(
        "Agregado ✅\n\n"
        f"{format_current_meal(current)}\n\n"
        "¿Querés agregar otro alimento?",
        reply_markup=ADD_MORE_MENU,
    )


async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    text = update.message.text.strip()

    state = user_states.get(user_id, {"mode": "menu"})

    if state["mode"].startswith("goal_") or state["mode"] == "confirm_personalized_goals":
        handled = await handle_goal_flow(
            update,
            user_id,
            text,
            state,
            user_states,
            MENU,
            update_goal,
        )

        if handled:
            return

    if text == "❌ Cancelar":
        user_states[user_id] = {"mode": "menu"}
        await update.message.reply_text("👌 Cancelado.", reply_markup=MENU)
        return

    if text == "➕ Cargar comida":
        user_states[user_id] = {"mode": "choosing_meal_type"}
        await update.message.reply_text("¿Qué comida querés cargar?", reply_markup=MEAL_TYPE_MENU)
        return

    if text == "📊 Resumen de hoy":
        await update.message.reply_text(summary_text(user_id), reply_markup=MENU)
        return
    if text == "🍽️ Comidas recomendadas":
        goal = get_or_create_goal()
        totals = get_totals_today()

        await update.message.reply_text(
            build_daily_meal_plan(totals, goal, user_id),
            reply_markup=MENU,
        )
        return


    if text == "📋 Ver comidas":
        meals = get_today_meals()

        if not meals:
            await update.message.reply_text("📭 No cargaste comidas hoy.", reply_markup=MENU)
            return

        msg = "📋 COMIDAS DE HOY\n\n"

        for meal in meals:
            msg += format_meal(meal) + "\n"

        await update.message.reply_text(msg, reply_markup=MENU)
        return

    if text == "🎯 Objetivos":
        goal = get_or_create_goal()
        profile = get_user_micro_profile(user_id)

        msg = (
            "🎯 OBJETIVOS DIARIOS\n\n"
            "🍽️ MACROS\n"
            f"🔥 Calorías: {fmt(goal.calories)}\n"
            f"🥩 Proteína: {fmt(goal.protein)}g\n"
            f"🍚 Carbs: {fmt(goal.carbs)}g\n"
            f"🥑 Grasas: {fmt(goal.fats)}g\n"
        )

        if profile:
            msg += "\n🧬 MICROS PERSONALIZADOS\n"

            for key in profile["active_micro_keys"]:
                data = profile["micro_goals"][key]
                msg += f"• {data['label']}: {data['goal']}{data['unit']}\n"
        else:
            msg += "\n🧬 MICROS\nTodavía no configuraste micros personalizados.\n"

        msg += "\nPara recalcularlos tocá editar."

        await update.message.reply_text(
            msg,
            reply_markup=GOAL_MENU,
        )
        user_states[user_id] = {"mode": "goal_menu"}
        return

    if text == "🗑️ Eliminar":
        meals = get_today_meals()

        if not meals:
            await update.message.reply_text("📭 No hay comidas para eliminar.", reply_markup=MENU)
            return

        buttons = []
        row = []

        for meal in meals:
            row.append(str(meal.id))

            if len(row) == 4:
                buttons.append(row)
                row = []

        if row:
            buttons.append(row)

        buttons.append(["🗑️ Eliminar todos"])
        buttons.append(["❌ Cancelar"])

        delete_menu = ReplyKeyboardMarkup(
            buttons,
            resize_keyboard=True,
        )

        msg = "🗑️ Elegí qué comida querés eliminar:\n\n"

        for meal in meals:
            msg += format_meal(meal) + "\n"

        user_states[user_id] = {"mode": "deleting"}

        await update.message.reply_text(
            msg,
            reply_markup=delete_menu,
        )
        return

    if state["mode"] == "goal_menu":
        if text == "✏️ Editar objetivos":
            start_goal_flow(user_states, user_id)

            await update.message.reply_text(
                get_goal_question("goal_sex"),
                reply_markup=get_goal_keyboard("goal_sex", MENU),
            )
            return

        await update.message.reply_text("Elegí una opción.", reply_markup=GOAL_MENU)
        return

    if state["mode"] == "choosing_meal_type":
        meal_types = {
            "🍳 Desayuno": "desayuno",
            "🍗 Almuerzo": "almuerzo",
            "☕ Merienda": "merienda",
            "🍽️ Cena": "cena",
            "🍪 Snack": "snack",
        }

        if text not in meal_types:
            await update.message.reply_text("Elegí una opción.", reply_markup=MEAL_TYPE_MENU)
            return

        user_states[user_id] = {
            "mode": "choosing_food",
            "current_meal": empty_current_meal(meal_types[text]),
        }

        await update.message.reply_text("Elegí un alimento o buscá uno:", reply_markup=FOOD_MENU)
        return

    if state["mode"] == "choosing_food":
        if text == "🔎 Buscar alimento":
            user_states[user_id]["mode"] = "writing_food_query"

            await update.message.reply_text(
                "Escribí el alimento.\n\n"
                "Ejemplos:\n"
                "huevo\n"
                "banana\n"
                "pollo\n"
                "arroz\n"
                "fideos",
                reply_markup=MENU,
            )
            return

        if text == "✍️ Manual macros":
            user_states[user_id]["mode"] = "writing_manual"

            await update.message.reply_text(
                "Escribí los macros manuales.\n\n"
                "Ejemplo:\n"
                "700 cal 45p 80c 20g pollo arroz",
                reply_markup=MENU,
            )
            return

        if text not in FOODS:
            await update.message.reply_text("Elegí un alimento o tocá buscar alimento.", reply_markup=FOOD_MENU)
            return

        selected_query = FOODS[text]
        user_states[user_id]["selected_query"] = selected_query

        if is_unit_food(selected_query):
            user_states[user_id]["mode"] = "choosing_units"

            await update.message.reply_text(
                f"Elegiste {text}.\n\n¿Cuántas unidades?",
                reply_markup=UNITS_MENU,
            )
            return

        user_states[user_id]["mode"] = "choosing_grams"

        await update.message.reply_text(
            f"Elegiste {text}.\n\n¿Cuántos gramos?",
            reply_markup=GRAMS_MENU,
        )
        return

    if state["mode"] == "writing_food_query":
        query = text
        user_states[user_id]["selected_query"] = query

        if is_unit_food(query):
            user_states[user_id]["mode"] = "choosing_units"

            await update.message.reply_text(
                f"Alimento: {query}\n\n¿Cuántas unidades?",
                reply_markup=UNITS_MENU,
            )
            return

        user_states[user_id]["mode"] = "choosing_grams"

        await update.message.reply_text(
            f"Alimento: {query}\n\n¿Cuántos gramos?",
            reply_markup=GRAMS_MENU,
        )
        return

    if state["mode"] == "choosing_units":
        if text in ["1", "2", "3", "4"]:
            units = int(text)

        elif text == "✍️ Unidades manual":
            user_states[user_id]["mode"] = "writing_units"

            await update.message.reply_text(
                "Escribí cuántas unidades.\nEjemplo: 2",
                reply_markup=MENU,
            )
            return

        else:
            await update.message.reply_text("Elegí unidades o manual.", reply_markup=UNITS_MENU)
            return

        await add_food_by_query(update, user_id, state["selected_query"], units=units)
        return

    if state["mode"] == "writing_units":
        try:
            units = int(text)
        except Exception:
            await update.message.reply_text("⚠️ Mandame solo un número.", reply_markup=MENU)
            return

        await add_food_by_query(update, user_id, state["selected_query"], units=units)
        return

    if state["mode"] == "choosing_grams":
        grams = None

        if text in ["50g", "100g", "150g", "200g", "250g", "300g"]:
            grams = float(text.replace("g", ""))

        elif text == "✍️ Gramos manual":
            user_states[user_id]["mode"] = "writing_grams"

            await update.message.reply_text(
                "Escribí los gramos.\nEjemplo: 120",
                reply_markup=MENU,
            )
            return

        else:
            await update.message.reply_text("Elegí gramos o manual.", reply_markup=GRAMS_MENU)
            return

        await add_food_by_query(update, user_id, state["selected_query"], grams=grams)
        return

    if state["mode"] == "writing_grams":
        try:
            grams = float(text.replace(",", ".").replace("g", ""))
        except Exception:
            await update.message.reply_text("⚠️ Mandame solo un número.", reply_markup=MENU)
            return

        await add_food_by_query(update, user_id, state["selected_query"], grams=grams)
        return

    if state["mode"] == "add_more":
        if text == "➕ Agregar otro alimento":
            user_states[user_id]["mode"] = "choosing_food"
            await update.message.reply_text("Elegí otro alimento:", reply_markup=FOOD_MENU)
            return

        if text == "✅ Terminar comida":
            await confirm_meal(update, user_id, state["current_meal"])
            return

        await update.message.reply_text("Elegí una opción.", reply_markup=ADD_MORE_MENU)
        return

    if state["mode"] == "writing_manual":
        parsed = parse_macros(text)

        if not parsed:
            await update.message.reply_text(
                "⚠️ No entendí. Usá formato:\n700 cal 45p 80c 20g pollo arroz",
                reply_markup=MENU,
            )
            return

        current = add_item_to_current_meal(state["current_meal"], parsed)

        user_states[user_id] = {
            "mode": "add_more",
            "current_meal": current,
        }

        await update.message.reply_text(
            "Agregado ✅\n\n"
            f"{format_current_meal(current)}\n\n"
            "¿Querés agregar otro alimento?",
            reply_markup=ADD_MORE_MENU,
        )
        return

    if state["mode"] == "confirming_meal":
        if text == "✅ Guardar":
            meal = create_meal(state["data"])
            user_states[user_id] = {"mode": "menu"}

            await update.message.reply_text(
                f"✅ Guardado:\n{format_meal(meal)}\n\n{summary_text(user_id)}",
                reply_markup=MENU,
            )
            return

        if text == "❌ No guardar":
            user_states[user_id] = {"mode": "menu"}
            await update.message.reply_text("❌ No lo guardé.", reply_markup=MENU)
            return

        await update.message.reply_text("Elegí una opción.", reply_markup=CONFIRM_MENU)
        return

    if state["mode"] == "deleting":
        if text == "🗑️ Eliminar todos":
            user_states[user_id] = {"mode": "confirm_delete_all"}

            await update.message.reply_text(
                "⚠️ ¿Seguro que querés eliminar TODAS las comidas de hoy?",
                reply_markup=CONFIRM_DELETE_ALL_MENU,
            )
            return

        if not text.isdigit():
            await update.message.reply_text("⚠️ Elegí un ID válido.", reply_markup=MENU)
            return

        meal = delete_meal(int(text))
        user_states[user_id] = {"mode": "menu"}

        if meal:
            await update.message.reply_text("🗑️ Comida eliminada.", reply_markup=MENU)
        else:
            await update.message.reply_text("⚠️ No encontré ese ID.", reply_markup=MENU)
        return

    if state["mode"] == "confirm_delete_all":
        if text == "✅ Sí, eliminar todo":
            count = delete_all_today_meals()
            user_states[user_id] = {"mode": "menu"}

            await update.message.reply_text(
                f"🗑️ Eliminé {count} comidas de hoy.",
                reply_markup=MENU,
            )
            return

        if text == "❌ No eliminar":
            user_states[user_id] = {"mode": "menu"}

            await update.message.reply_text(
                "👌 No eliminé nada.",
                reply_markup=MENU,
            )
            return

        await update.message.reply_text(
            "Elegí una opción.",
            reply_markup=CONFIRM_DELETE_ALL_MENU,
        )
        return

    parsed = parse_macros(text)

    if parsed:
        data = {
            "meal_type": "comida",
            "items": [parsed["description"]],
            **parsed,
        }

        await confirm_meal(update, user_id, data)
        return

    await update.message.reply_text("Usá los botones 👇", reply_markup=MENU)


def run_bot():
    async def main():
        app = Application.builder().token(TELEGRAM_TOKEN).build()

        app.add_handler(CommandHandler("start", start))
        app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))

        print("🤖 Macro tracker activo...")

        await app.initialize()
        await app.start()
        await app.updater.start_polling()

        while True:
            await asyncio.sleep(3600)

    asyncio.run(main())