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

## Deploying on AWS EC2

### 1. Launch and Prepare EC2 Instance
- Launch an Ubuntu EC2 instance from the AWS Console.
- Download your `.pem` key file when creating the instance.
- In the AWS Console, find your instance's public DNS or IP address.

### 2. Connect to EC2 via SSH
- Open your terminal (on your local machine).
- Set permissions for your key file:
  ```sh
  chmod 400 /path/to/your-key.pem
  ```
- Connect to your instance:
  ```sh
  ssh -i /path/to/your-key.pem ubuntu@your-ec2-public-dns
  ```
  Replace `/path/to/your-key.pem` with your key file path, and `your-ec2-public-dns` with your instance's DNS or IP.

### 3. Set Up the Project on EC2
- Clone or upload your project code to the EC2 instance.
- (Optional) Set up a Python virtual environment:
  ```sh
  python3 -m venv venv
  source venv/bin/activate
  ```
- Install dependencies:
  ```sh
  pip install -r requirements.txt
  ```
- Create your `.env` file and fill in all required API keys and secrets.
- Run your bot:
  ```sh
  python main.py
  ```
  Or, if using the virtual environment:
  ```sh
  venv/bin/python main.py
  ```
- To keep the bot running after logout:
  ```sh
  nohup python main.py &
  ```
  Or with venv:
  ```sh
  nohup venv/bin/python main.py &
  ```

## License
MIT
