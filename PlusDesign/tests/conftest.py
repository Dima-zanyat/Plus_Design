"""
Фикстуры для тестирования маршрутов и моделей проекта.

Этот модуль содержит набор вспомогательных фикстур, которые упрощают
написание тестов. В фикстурах определены:

- абсолютные URL-адреса основных страниц (homepage, contact, service)
- URL-адрес списка проектов
- создание тестового объекта `Projects` с минимально необходимыми данными
  (включая тестовый файл изображения)
- URL-адрес детальной страницы проекта
- URL-адрес формы создания заказа

Фикстуры используют метку pytest.mark.django_db —
все операции с базой данных выполняются в изолированной тестовой среде.
"""

import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse

from projects.models import Projects

pytestmark = pytest.mark.django_db


@pytest.fixture
def homepage_abolute_url():
    return reverse('main:homepage')


@pytest.fixture
def contact_abolute_url():
    return reverse('main:contact')


@pytest.fixture
def service_abolute_url():
    return reverse('main:service')


@pytest.fixture
def project_list_absolute_url():
    return reverse('projects:list')


@pytest.fixture
def project():
    image = SimpleUploadedFile(
        name='test.jpg',
        content=b'\x47\x49\x46\x38\x39\x61',
        content_type='image/gif'
    )
    return Projects.objects.create(
        title='TestTitle',
        slug='TestSlug',
        image=image,
        description='Описание тестового проекта'
    )


@pytest.fixture
def project_detail_absolute_url(project):
    return project.get_absolute_url()


@pytest.fixture
def orders_create_absolute_url():
    return reverse('orders:create')
