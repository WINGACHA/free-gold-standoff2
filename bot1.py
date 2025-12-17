import telebot
from telebot import types

bot = telebot.TeleBot('8275252781:AAGPh-jMpntuplwu52_hnaYUcTcYEYF3nTw')

@bot.message_handler(commands=['start'])
def get_photo(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('Тогда перейти на сайт', url='https://google.com'))
    bot.reply_to(message, 'Хочешь бесплатную голду в Standoff2?', reply_markup=markup)

bot.polling(none_stop=True)