# NutriScan Bot

Explore packaged food ingredients with a Telegram bot that combines image recognition and nutrition rules.

A Telegram bot that reads nutrition label photos using Claude Vision and flags health concerns.

## Local setup

In a Python virtual environment, run `python -m pip install -r requirements.txt`. Configure the Telegram bot token and Gemini credential privately as referenced in `app/bot.py` and `app/vision.py`, then run `python main.py` with a test bot.
