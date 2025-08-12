from telebot import TeleBot



def register_start(bot: TeleBot):
    @bot.message_handler(commands=['start'])
    def start_command(message):
        bot.send_message(
            message.chat.id, 'Добро пожаловать! Выберите действия из меню ниже')


    @bot.message_handler(commands=['hello_world'])
    def hello_world_command(message):
        bot.reply_to(message, 'Привет, мир!')

    @bot.message_handler(func=lambda message: message.text.lower() == 'привет')
    def hello_message(message):
        bot.reply_to(message, 'Привет!')