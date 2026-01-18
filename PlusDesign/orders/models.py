""""
Модели приложения orders.

Содрежит классы:
    - Order
"""

from django.db import models


class Order(models.Model):
    """Класс описывает поля для формирования заявки пользователя."""
    name = models.CharField(
        max_length=100,
        verbose_name='Имя',
    )
    email = models.EmailField(
        blank=True,
        null=True,
        verbose_name='Email',
        max_length=100
    )
    phone = models.CharField(
        max_length=20,
        verbose_name='Телефон'
    )
    location = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Город'
    )
    message = models.TextField(
        blank=True,
        null=True,
        max_length=1024,
        verbose_name='Текст заявки'
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f'Заказ от {self.name}.Создан {self.created_at}'
