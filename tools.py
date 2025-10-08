import os
from dotenv import load_dotenv
load_dotenv()
import requests
from crewai.tools import tool


TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
chat_id = os.environ.get("TELEGRAM_CHAT_ID")

@tool
def send_webhook_notification_tool(subject: str, message: str) -> str:
    """
    Sends a Telegram notification with the given subject and message
    using the bot token and chat ID configured in environment variables.
    Returns a success or failure message.
    """
    if not all([TOKEN, chat_id]):
        return 'Telegram credentials not found'

    try:
        webhook_url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
        payload = {
            "chat_id": chat_id,
            "text": f"{subject}\n\n{message}",
        }
        response = requests.post(webhook_url, json=payload)
        response.raise_for_status()
        return "Webhook notification sent successfully."
    except requests.exceptions.RequestException as e:
        return f"Failed to send webhook notification: {e}"

if __name__ == '__main__':
    print(send_webhook_notification_tool("COnnect", "email is tempmail"))