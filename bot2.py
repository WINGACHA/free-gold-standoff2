import telebot

TOKEN = "8280046591:AAE8Jer-e4yN1hFiTwFNZXaznzAQcTxCMaE"
bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "Хочешь — отправлю видео? Напиши: да или нет"
    )


@bot.message_handler(content_types=['text'])
def send_video_handler(message):
    if message.text.lower() == 'да':
        try:
            with open('images/vid1.mp4', 'rb') as video:
                bot.send_video(
                    message.chat.id,
                    video,
                    caption='Ок'
                )
        except Exception as e:
            bot.send_message(message.chat.id, f'Ошибка: {e}')
    else:
        bot.send_message(message.chat.id, 'Хорошо, не буду ')


bot.polling(none_stop=True)