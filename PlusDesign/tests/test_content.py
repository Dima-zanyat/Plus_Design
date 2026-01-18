"""
Тестирование контента
Модуль содерэжит следущие тесты:
    - test_projects_on_page - тест на соответствие количества
    объектов на странице
    - test_page_data_on_detail_page - тест на соответсвие данных
    со страницы
    с данными их БД
    - test_form_availability_form_on_order_form - тест на наличии
    формы на странице
"""

import pytest

from projects.models import Projects


@pytest.mark.django_db
def test_projects_on_page(client, request, project):
    """
    тест на соответствие количества
    объектов на странице
    """
    response = client.get(
        request.getfixturevalue('project_list_absolute_url')
    )
    assert len(response.context['object_list']) == Projects.objects.count()


@pytest.mark.django_db
def test_page_data_on_detail_page(client, request, project):
    """
    тест на соответсвие данных
    страницы с даными из БД
    """
    response = client.get(request.getfixturevalue(
        'project_detail_absolute_url')
    )
    project_response = response.context['object']
    project = Projects.objects.get()
    assert project_response.title == project.title
    assert project_response.slug == project.slug
    assert project_response.image == project.image
    assert project_response.description == project.description


@pytest.mark.django_db
def test_form_availability_form_on_order_form(client, request):
    """
    тест на наличии
    формы на странице
    """
    response = client.get(request.getfixturevalue(
        'orders_create_absolute_url')
    )
    assert 'form' in response.context
