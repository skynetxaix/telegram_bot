#!/usr/bin/python
import os
import telebot

# گرفتن توکن از متغیر محیطی Render
API_TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(API_TOKEN)

# پاسخ به دستورات /start و /help
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "سلام! من اکو‌بات هستم — هرچی بگی همون رو تکرار می‌کنم.")

# پاسخ به همه پیام‌های متنی
@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, message.text)

# اجرای بی‌نهایت
if __name__ == "__main__":
    bot.infinity_polling(timeout=20, long_polling_timeout=90)
