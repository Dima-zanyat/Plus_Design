"""
Файл моделей приложения users.
Модели:
    - User - Переопределение стандартного класса User для
    расширения функционала.
"""

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Кастомная модель пользователя.

    Расширяет стандартного AbstractUser.
    Добавленные поля:
        - bio - Биография
        - phone - Телефон
        - avatar - Фото пользователя
    """

    bio = models.TextField(
        verbose_name='Биография',
        max_length=256,
        blank=True
    )
    phone = models.CharField(
        verbose_name="Телефон",
        max_length=30,
        blank=True
    )
    avatar = models.ImageField(
        upload_to='avatars/',
        blank=True
    )

    def __str__(self):
        return self.username
