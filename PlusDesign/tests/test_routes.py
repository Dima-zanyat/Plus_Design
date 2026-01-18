"""
Файл с тестами для проверки маршрутов
Список тестов:
    - test_availability_for_user - Тесты проверяют доступность
    странц любому пользователю.
"""

from http import HTTPStatus

import pytest


@pytest.mark.django_db
@pytest.mark.parametrize(
    'fixture_name, http_status',
    [
        ('homepage_abolute_url', HTTPStatus.OK),
        ('contact_abolute_url', HTTPStatus.OK),
        ('service_abolute_url', HTTPStatus.OK),
        ('project_list_absolute_url', HTTPStatus.OK),
        ('project_detail_absolute_url', HTTPStatus.OK),
    ]
)
def test_availability_for_user(client, request, fixture_name, http_status):
    """Проверяет доступность страницы для любого пользователя."""
    url = request.getfixturevalue(fixture_name)
    assert (
        client.get(url).status_code == http_status
    )
