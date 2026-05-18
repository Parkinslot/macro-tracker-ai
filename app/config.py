import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
USDA_API_KEY = os.getenv("USDA_API_KEY")

if not TELEGRAM_TOKEN:
    raise ValueError("Falta TELEGRAM_TOKEN en .env")

if not TELEGRAM_CHAT_ID:
    print("⚠️ Falta TELEGRAM_CHAT_ID en .env. Los recordatorios no se enviarán.")

if not USDA_API_KEY:
    print("⚠️ Falta USDA_API_KEY en .env. La búsqueda USDA no funcionará.")