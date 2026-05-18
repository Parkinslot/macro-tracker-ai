import urllib.parse
import urllib.request

from apscheduler.schedulers.background import BackgroundScheduler

from app.config import TELEGRAM_TOKEN, TELEGRAM_CHAT_ID


def send_telegram_message(message: str):
    if not TELEGRAM_CHAT_ID:
        print("⚠️ Falta TELEGRAM_CHAT_ID en .env")
        return

    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"

    data = urllib.parse.urlencode({
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message
    }).encode()

    try:
        urllib.request.urlopen(url, data=data, timeout=10)
    except Exception as e:
        print(f"❌ Error enviando Telegram: {e}")


def remind_macros():
    send_telegram_message(
        "🍽️ Recordatorio de macros\n\n"
        "¿Ya anotaste tus comidas?\n\n"
        "Podés cargar:\n"
        "• desayuno\n"
        "• almuerzo\n"
        "• merienda\n"
        "• cena\n"
        "• snack"
    )


def start_scheduler():
    scheduler = BackgroundScheduler()

    scheduler.add_job(remind_macros, "cron", hour=15, minute=0)
    scheduler.add_job(remind_macros, "cron", hour=23, minute=0)

    scheduler.start()

    print("⏰ Recordatorios de macros iniciados.")