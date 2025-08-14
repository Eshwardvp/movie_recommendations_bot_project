from telegram import Bot
import os
from dotenv import load_dotenv

load_dotenv()
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
bot = Bot(token=TELEGRAM_BOT_TOKEN)

def send_telegram_message(chat_id, message):
    bot.send_message(chat_id=chat_id, text=message)
