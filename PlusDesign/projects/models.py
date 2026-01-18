"""
Модели приложения projects

Приложение содержит следующие модели:
    - Projects - Основная модель проекта
    - ProjectImage - Модель изображения связанная
    с проектом через внешний ключ.
"""

from django.db import models
from django.urls import reverse
from pytils.translit import slugify


class Projects(models.Model):
    """
    Модель проекта.

    Содрежит основную информацию о проекте.
    Основные поля:
        - title - Заголовок проекта
        - description - Подробное описание
        - created_at - Дата создания (автоматически)
        - image - Главная иллюстрация проекта
        - is_published - флаг статуса публикации
        - slug - Уникальные url - идентификатор проекта
    Методы:
        - __str__ - строковое представление объекта
        - save - автоматически создает уникальный слаг при
        сохранении объекта
        - get_absolute_url - Возвращает url для просмотра детальной страницы.
    """
    title = models.CharField(max_length=256)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(
        upload_to='products/%Y/%m/%d',
        blank=True,
    )
    is_published = models.BooleanField(default=True)
    slug = models.SlugField(
        unique=True,
        max_length=100)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            max_length_slug = self._meta.get_field('slug').max_length
            base_slug = slugify(self.title)[:max_length_slug]
            slug = base_slug
            counter = 1

            existing_slug = Projects.objects.filter(
                slug__startswith=base_slug).values_list('slug', flat=True)

            while slug in existing_slug:
                suffix = f'-{counter}'
                slug = f'{base_slug[:max_length_slug - len(suffix)]}{suffix}'
                counter += 1

            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("projects:detail",
                       kwargs={"pk": self.pk,
                               "slug": self.slug
                               }
                       )


class ProjectImage(models.Model):
    """
    Модель изображений

    Вспомогательная модель для класса Projects
    Основные поля:
        - project - поле связано с моделью Projects через внешний ключ
        - image - Поля изображений проекта
        - order - порядок отображения картинок
    """
    project = models.ForeignKey(
        Projects,
        on_delete=models.CASCADE,
        related_name='images'
    )
    image = models.ImageField(
        upload_to='projects/%Y/%m/%d',
        blank=True
    )
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f'{self.project.title} - {self.id}'
