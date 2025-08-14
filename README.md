# AI Movie Recommendation Agent

This project is a Python-based AI agent that sends weekly movie recommendations to users via Telegram and WhatsApp.

## Features
- Movie recommendation engine using TMDB API
- Telegram bot integration
- WhatsApp integration via Twilio
- Automated weekly scheduling

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Set up your API keys for TMDB, Telegram, and Twilio in a `.env` file.
3. Run the bot: `python main.py`

## Project Structure
- `main.py` - Entry point
- `recommender.py` - Movie recommendation logic
- `telegram_bot.py` - Telegram bot integration
- `whatsapp_bot.py` - WhatsApp integration
- `scheduler.py` - Weekly scheduling logic

## License
MIT
