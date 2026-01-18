"""
Файл представлений приложения projects
Список представлений:
    - ProjectList - представление CBV на основе ListView для
    списка проектов.
    - ProjectDetail - представление CBV на основе DetailView для
    детальной информации о проекте
"""

import logging

from django.views.generic import DetailView, ListView

from .constant import NUMBER_OF_POSTS_ON_PAGE
from .models import Projects

logger = logging.getLogger('PlusDesign')


class ProjectListView(ListView):
    """
    Представление списка проектов

    Подключена модель Projects.Использован шаблон list_projects.html
    с пагинацией страниц
    Переопределенные методы:
        - get_queryset - Возвращает quaryset опубликованых проектов
        отсортированых по дате создания
    """
    model = Projects
    template_name = 'projects/list_projects.html'
    paginate_by = NUMBER_OF_POSTS_ON_PAGE

    def get_queryset(self):
        try:
            logger.debug('Вызван ProjectListView.get_queryset')
            queryset = (
                Projects.objects.filter(
                    is_published=True).order_by('-created_at')
            )
            logger.info(
                f'Получено {queryset.count()} опубликованных проектов.'
            )
            return queryset
        except Exception as e:
            logger.error(f'Ошибка при получениии queryset: {e}')
            return Projects.objects.none()


class ProjectDetailView(DetailView):
    """
    Представление детальной информации о проекте.

    Подключена модель Projects. Использован шаблон detail_projects.html
    аргументами для получения объекта являются pk и slug.
    Переопределенные методы:
        - get_queryset - Возвращает quaryset опубликованых проектов
        - get_context_data - Вызывает родительский context и добавляет
        ключ 'images' из Модели Projects.Связные объекты модели Projects.
    """
    model = Projects
    template_name = 'projects/detail_projects.html'
    pk_url_kwarg = 'pk'
    slug_url_kwarg = 'slug'

    def get_queryset(self):
        try:
            logger.debug('Вызван ProjectDetailView.get_queryset')
            queryset = (
                Projects.objects.filter(
                    is_published=True)
            )
            logger.info(
                f'Получено {queryset.count()} опубликованных проектов.'
            )
            return queryset
        except Exception as e:
            logger.error(f'Ошибка при получениии queryset: {e}')
            return Projects.objects.none()

    def get_object(self, queryset=None):
        logger.debug('Получаем запрашиваемый объект.')
        obj = super().get_object(queryset)
        logger.info(
            f'Запрашиваемый объект получен: id={obj.id},slug={obj.slug},'
            f'Название={obj.title}'
        )
        return obj

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['images'] = self.object.images.all()
        return context
