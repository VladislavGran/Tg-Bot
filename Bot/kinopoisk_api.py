import requests
from config import API_KEY


def make_request(endpoint, params=None):
    """
    Выполняет GET-запрос к API Кинопоиска с заданным endpoint и параметрами.
    """
    base_url = "https://api.kinopoisk.dev/v1.4"
    headers = {
        "accept": "application/json",
        "X-API-KEY": API_KEY
    }

    response = requests.get(f"{base_url}/{endpoint}", headers=headers, params=params)

    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"Ошибка при запросе к API Кинопоиска: {response.status_code}")


def search_movie(movie_name):
    """
    Ищет фильм в API по названию.
    """
    params = {
        'page': 1,
        'limit': 10,
        'query': movie_name
    }
    data = make_request("movie/search", params)

    if data.get('docs'):
        movie = data['docs'][0]
        return {
            'title': movie.get('name', 'Название неизвестно'),
            'year': movie.get('year', 'Год неизвестен'),
            'description': movie.get('description', 'Описание отсутствует'),
            'rating': movie.get('rating', {}).get('kp', 'Нет рейтинга'),
            'genres': ", ".join([g.get('name', 'Неизвестно') for g in movie.get('genres', [])]),
            'age_rating': movie.get('ageRating', 'Не указано'),
            'poster_url': movie.get('poster', {}).get('url', None)
        }
    return None


def search_movies_by_rating(min_rating):
    """
    Ищет фильмы в API по заданному минимальному рейтингу.
    """
    params = {
        'page': 1,
        'limit': 10,
        'rating.kp': min_rating
    }
    data = make_request('movie',params)

    if data.get('docs'):
        movies = []
        for movie in data['docs']:
            movies.append({
                'title': movie.get('name', 'Название неизвестно'),
                'year': movie.get('year', 'Год неизвестен'),
                'description': movie.get('description', 'Описание отсутствует'),
                'rating': movie.get('rating', {}).get('kp', 'Нет рейтинга'),
                'genres': ", ".join([g.get('name', 'Неизвестно') for g in movie.get('genres', [])]),
                'age_rating': movie.get('ageRating', 'Не указано'),
                'poster_url': movie.get('poster', {}).get('url', None)
            })
        return movies
    return None


def search_movie_by_budget(min_budget, max_budget):
    """
    Ищет фильмы в API по диапазону бюджета.
    """
    params = {
        'page': 1,
        'limit': 10,
        'budget.value': f"{min_budget}-{max_budget}"
    }
    data = make_request('movie', params)

    if data.get('docs'):
        movies = []
        for movie in data['docs']:
            movies.append({
                'title': movie.get('name', 'Название неизвестно'),
                'year': movie.get('year', 'Год неизвестен'),
                'description': movie.get('description', 'Описание отсутствует'),
                'rating': movie.get('rating', {}).get('kp', 'Нет рейтинга'),
                'genres': ", ".join([g.get('name', 'Неизвестно') for g in movie.get('genres', [])]),
                'age_rating': movie.get('ageRating', 'Не указано'),
                'budget': movie.get('budget', {}).get('value', 'Неизвестно'),
                'poster_url': movie.get('poster', {}).get('url', None)
            })
        return movies
    return None