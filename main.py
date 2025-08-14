import schedule
import time
from recommender import get_weekly_recommendation
from telegram_bot import send_telegram_message
from whatsapp_bot import send_whatsapp_message
from dotenv import load_dotenv
import os

load_dotenv()

TELEGRAM_CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')
WHATSAPP_TO = os.getenv('WHATSAPP_TO')


def job():
    movie = get_weekly_recommendation()
    send_telegram_message(TELEGRAM_CHAT_ID, movie)
    send_whatsapp_message(WHATSAPP_TO, movie)


schedule.every().monday.at("10:00").do(job)

if __name__ == "__main__":
    print("Scheduler started. Waiting for next scheduled job...")
    while True:
        schedule.run_pending()
        time.sleep(60)
