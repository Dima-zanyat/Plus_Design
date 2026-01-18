"""Фаил проверки работы API DaData"""

import json
from http import HTTPStatus
from unittest.mock import patch

import pytest
from django.urls import reverse

ZERO_INDEX = 0


@pytest.mark.django_db
def test_dadata_api(client):
    """
    Проверка работы прокси API DaData.
    Мокируем ответ от DaData и проверяем, что наш эндпоинт возвращает его.
    """
    url = reverse('dadata_api:dadata-address')  # путь к вашему proxy view

    # Подготовка мок-ответа от DaData
    mock_response = {
        "suggestions": [
            {"value": "Москва, Россия"},
            {"value": "Московская область, Россия"}
        ]
    }

    # Мокаем fetch/requests.post внутри вашего view
    with patch('api_dadata.views.requests.post') as mock_post:
        mock_post.return_value.status_code = HTTPStatus.OK
        mock_post.return_value.json.return_value = mock_response

        response = client.post(url, data=json.dumps(
            {"query": "москва"}), content_type="application/json")

    assert response.status_code == HTTPStatus.OK
    data = response.json()
    assert "suggestions" in data
    assert data["suggestions"][ZERO_INDEX]["value"] == "Москва, Россия"
