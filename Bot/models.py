from peewee import Model, CharField, DateTimeField, IntegerField
from playhouse.db_url import connect
from datetime import datetime



db = connect('sqlite:///history.db')

class QueryHistory(Model):
    user_id = IntegerField()  # Идентификатор пользователя
    movie_name = CharField()  # Название фильма
    query_date = DateTimeField(default=datetime.now)  # Дата запроса

    class Meta:
        database = db


db.connect()
db.create_tables([QueryHistory])

def save_query_history(user_id, movie_name):
    """Сохраняет запрос в базе данных."""
    QueryHistory.create(user_id=user_id, movie_name=movie_name)