import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def send_message(text):
    if not TOKEN:
        print("ERROR: TELEGRAM_TOKEN не найден!")
        return

    if not CHAT_ID:
        print("ERROR: TELEGRAM_CHAT_ID не найден!")
        return

    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": text
    }

    response = requests.post(url, data=data)

    print("TG response:", response.text)
    return response
