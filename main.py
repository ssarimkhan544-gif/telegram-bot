import os
import telebot
from flask import Flask
from threading import Thread

# 1. Telegram Bot Token
BOT_TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)

# 2. Web Server Code (Bot ko 24/7 chalu rakhne ke liye)
app = Flask('')

@app.route('/')
def home():
    return "Bot is Alive and Running 24/7!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

# 3. Channel Checker Command Handler
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Hello! Main Channel Checker Bot hoon. Mujhe apne channel me Admin banayein taaki main kaam kar sakoon.")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, "Bot working perfectly!")

# 4. Bot ko Start karne ka tarika
if __name__ == "__main__":
    keep_alive()
    print("Bot is starting...")
    bot.infinity_polling()
  
