import requests
from config import API_KEY



def search_movie(movie_name):
    """Ищет фильм в API по названию."""
    url = f'https://api.kinopoisk.dev/v1.4/movie/search?page=1&limit=10&query={movie_name}'
    headers = {'X-API-KEY': API_KEY}

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        data = response.json()
        if data.get('docs'):
            movie = data['docs'][0]
            title = movie.get('name', 'Название неизвестно')
            year = movie.get('year', 'Год неизвестен')
            description = movie.get('description', 'Описание отсутствует')
            rating = movie.get('rating', {}).get('kp', 'Нет рейтинга')

            # Исправлено: извлечение жанров
            genres_list = movie.get('genres', [])
            genres = ", ".join([g.get('name', 'Неизвестно') for g in genres_list])

            age_rating = movie.get('ageRating', 'Не указано')
            poster_url = movie.get('poster', {}).get('url', None)

            return {
                'title': title,
                'year': year,
                'description': description,
                'rating': rating,
                'genres': genres,
                'age_rating': age_rating,
                'poster_url': poster_url
            }
        else:
            return None
    else:
        raise Exception('Ошибка при запросе к API Кинопоиска.')



def search_movies_by_rating(min_rating):
    """Ищет фильмы в API по заданному диапазону рейтинга."""
    url = f'https://api.kinopoisk.dev/v1.4/movie?page=1&limit=10&selectFields=&rating.kp={min_rating}'
    headers = {'X-API-KEY': API_KEY}

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        data = response.json()
        if data.get('docs'):
            movies = []
            for movie in data['docs']:
                title = movie.get('name', 'Название неизвестно')
                year = movie.get('year', 'Год неизвестен')
                description = movie.get('description', 'Описание отсутствует')
                rating = movie.get('rating', {}).get('kp', 'Нет рейтинга')
                genres_list = movie.get('genres', [])
                genres = ", ".join([g.get('name', 'Неизвестно') for g in genres_list])
                age_rating = movie.get('ageRating', 'Не указано')
                poster_url = movie.get('poster', {}).get('url', None)

                movies.append({
                    'title': title,
                    'year': year,
                    'description': description,
                    'rating': rating,
                    'genres': genres,
                    'age_rating': age_rating,
                    'poster_url': poster_url
                })
            return movies
        else:
            return None
    else:
        raise Exception('Ошибка при запросе к API Кинопоиска.')



def search_movie_by_budget(min_budget, max_budget):
    """Ищет фильмы в API по диапазону бюджета."""
    url = f'https://api.kinopoisk.dev/v1.4/movie?page=1&limit=10&budget.value={min_budget}-{max_budget}'
    headers = {'X-API-KEY': API_KEY}

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        data = response.json()
        if data.get('docs'):
            movies = []
            for movie in data['docs']:
                title = movie.get('name', 'Название неизвестно')
                year = movie.get('year', 'Год неизвестен')
                description = movie.get('description', 'Описание отсутствует')
                rating = movie.get('rating', {}).get('kp', 'Нет рейтинга')
                genres_list = movie.get('genres', [])
                genres = ", ".join([g.get('name', 'Неизвестно') for g in genres_list])
                age_rating = movie.get('ageRating', 'Не указано')
                budget = movie.get('budget', {}).get('value', 'Неизвестно')
                poster_url = movie.get('poster', {}).get('url', None)

                movies.append({
                    'title': title,
                    'year': year,
                    'description': description,
                    'rating': rating,
                    'genres': genres,
                    'age_rating': age_rating,
                    'budget': budget,
                    'poster_url': poster_url
                })

            return movies
        else:
            return None
    else:
        raise Exception('Ошибка при запросе к API Кинопоиска.')