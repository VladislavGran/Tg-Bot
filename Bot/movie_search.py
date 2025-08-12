from telebot import TeleBot
from kinopoisk_api import search_movie, search_movie_by_budget, search_movies_by_rating
from models import save_query_history, QueryHistory



def register_movie_search(bot: TeleBot):

    # Поиск фильма/сериала по названию
    @bot.message_handler(commands=['movie_search'])
    def find_movie_command(message):
        bot.reply_to(message, 'Введите название фильма:')
        bot.register_next_step_handler(message, find_movie_response)

    def find_movie_response(message):
        movie_name = message.text
        user_id = message.from_user.id

        save_query_history(user_id, movie_name)
        try:
            movie = search_movie(movie_name)
            if movie:
                reply = (
                    f"Название: {movie['title']}\n"
                    f"Год: {movie['year']}\n"
                    f"Рейтинг: {movie['rating']}\n"
                    f"Описание: {movie['description']}\n"
                    f"Жанр: {movie['genres']}\n"
                    f"Возрастной рейтинг: {movie['age_rating']}"
                )
                bot.reply_to(message, reply)
                if movie['poster_url']:
                    bot.send_photo(message.chat.id, movie['poster_url'])
            else:
                bot.reply_to(message, 'Фильм не найден. Попробуйте уточнить запрос.')
        except Exception as e:
            bot.reply_to(message, f'Ошибка: {e}')




# Поиск фильма по рейтингу
    @bot.message_handler(commands=['movie_by_rating'])
    def find_movies_by_rating_command(message):
        bot.reply_to(message, 'Введите минимальный рейтинг (от 0 до 10)')
        bot.register_next_step_handler(message, find_movies_by_rating_response)

    def find_movies_by_rating_response(message):
        try:
            user_id = message.from_user.id
            min_rating = float(message.text)

            if 0 <= min_rating <= 10:
                movies = search_movies_by_rating(min_rating=min_rating)

                if movies:
                    for movie in movies:
                        save_query_history(user_id, movie['title'])

                        reply = (
                            f"Название: {movie['title']}\n"
                            f"Год: {movie['year']}\n"
                            f"Рейтинг: {movie['rating']}\n"
                            f"Описание: {movie['description']}\n"
                            f"Жанр: {movie['genres']}\n"
                            f"Возрастной рейтинг: {movie['age_rating']}"
                        )
                        bot.reply_to(message, reply)
                        if movie['poster_url']:
                            bot.send_photo(message.chat.id, movie['poster_url'])
                else:
                    bot.reply_to(message, 'Фильмы с таким рейтингом не найдены.')
            else:
                bot.reply_to(message, 'Рейтинг должен быть от 0 до 10. Попробуйте снова.')
        except Exception as e:
            bot.reply_to(message, f'Ошибка: {e}')


    # Поиск фильма/сериала по бюджету
    @bot.message_handler(commands=['budget_movie'])
    def find_movie_by_budget_command(message):
        bot.reply_to(message, 'Введите минимальный и максимальный бюджет (через дефис). Например: 1000-6666666')
        bot.register_next_step_handler(message, find_movie_by_budget_response)

    def find_movie_by_budget_response(message):
        try:
            user_id = message.from_user.id

            # Извлечение минимального и максимального бюджета из сообщения
            budgets = message.text.split('-')
            min_budget = int(budgets[0].strip()) if budgets[0].strip().isdigit() else None
            max_budget = int(budgets[1].strip()) if len(budgets) > 1 and budgets[1].strip().isdigit() else None

            if min_budget is None or max_budget is None or min_budget > max_budget:
                bot.reply_to(message, 'Укажите корректный диапазон бюджетов')
                return

            # Вызов функции поиска фильмов по бюджету
            movies = search_movie_by_budget(min_budget=min_budget, max_budget=max_budget)
            if movies:
                for movie in movies:
                    if movie['title']:
                        save_query_history(user_id, movie['title'])
                    else:
                        save_query_history(user_id, 'Неизвестное название')

                    reply = (
                        f"Название: {movie['title']}\n"
                        f"Год: {movie['year']}\n"
                        f"Рейтинг: {movie['rating']}\n"
                        f"Описание: {movie['description']}\n"
                        f"Жанр: {movie['genres']}\n"
                        f"Возрастной рейтинг: {movie['age_rating']}\n"
                        f"Бюджет: {movie['budget']}"
                    )
                    bot.reply_to(message, reply)
                    if movie['poster_url']:
                        bot.send_photo(message.chat.id, movie['poster_url'])
            else:
                bot.reply_to(message, 'Фильмы с заданным бюджетом не найдены. Попробуйте изменить параметры поиска.')
        except ValueError:
            bot.reply_to(message, 'Введите корректный диапазон бюджетов в формате "минимум-максимум"')
        except Exception as e:
            bot.reply_to(message, f'Ошибка: {e}')




# Команда для просмотра истории запросов
    @bot.message_handler(commands=['history'])
    def show_history(message):
        user_id = message.from_user.id  # Получаем ID пользователя
        queries = QueryHistory.select().where(QueryHistory.user_id == user_id).order_by(QueryHistory.query_date.desc())

        if queries:
            history = "История ваших запросов:\n"
            for query in queries:
                history += f"{query.query_date.strftime('%Y-%m-%d %H:%M:%S')} - {query.movie_name}\n"
            bot.reply_to(message, history)
        else:
            bot.reply_to(message, "Ваша история запросов пуста.")
