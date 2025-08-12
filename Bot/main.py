import telebot
from telebot.types import BotCommand
from config import BOT_TOKEN
from movie_search import register_movie_search
from start import register_start


# Создаем бота
bot = telebot.TeleBot(BOT_TOKEN)

register_movie_search(bot)
register_start(bot)


# Меню с кнопкой
def menu_commands():
    commands = [
        BotCommand('start', 'Начало работы.'),
        BotCommand('hello_world', 'Hello world!'),
        BotCommand('movie_search', 'Поиск по названию.'),
        BotCommand('movie_by_rating', 'Поиск по рейтингу.'),
        BotCommand('budget_movie', 'Поиск по бюджету.'),
        BotCommand('history', 'История поиска.')
    ]
    bot.set_my_commands(commands)


# Запускаем бота
if __name__ == '__main__':
    print('Бот запущен.')
    menu_commands()
    bot.polling()