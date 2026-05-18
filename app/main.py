from app.database import init_db
from app.telegram_bot import run_bot
from app.reminders import start_scheduler


def main():
    print("🚀 Iniciando Macro Tracker...")
    init_db()
    print("✅ Base de datos lista.")

    start_scheduler()

    run_bot()


if __name__ == "__main__":
    main()