import requests
from config import BOT_TOKEN, CHAT_ID


MAIN_MENU = [
    ["📊 Current Status"],
    ["📜 History"],
    ["⚙️ Setup Information"]
]


def send_message(chat_id, message, keyboard=None):

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    payload = {
        "chat_id": chat_id,
        "text": message
    }

    if keyboard is not None:

        payload["reply_markup"] = {
            "keyboard": keyboard,
            "resize_keyboard": True,
            "one_time_keyboard": False
        }

    response = requests.post(
        url,
        json=payload
    )

    return response.json()