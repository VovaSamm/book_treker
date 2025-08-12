from django.db import models

# Создание модели книги
class Book(models.Model):
    title = models.CharField(max_length=100)  # Название книги
    author = models.CharField(max_length=100)  # Автор книги (опечатка исправлена)
    read = models.BooleanField(default=False)  # Прочитана ли книга (по умолчанию False)

    def __str__(self):  # Исправлено имя метода на __str__
        return self.title

    class Meta:
        db_table = 'Книги'  # Имя таблицы в базе данных