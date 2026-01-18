"""Файл представлений для api_dadata."""

import logging
import requests

from django.conf import settings
from django.http import JsonResponse
from django.views import View

logger = logging.getLogger('PlusDesign')


class DaDataAdressView(View):
    """
    Обрабатывает POST-запросы для подсказок адресов через сервис DaData.

    View принимает JSON-структуру в теле запроса, содержащую параметр "query"
    (часть адреса, введённая пользователем). Далее происходит следующее:

    1. Получение API-токена из Django settings.
    2. Декодирование исходного тела запроса.
    3. Пересылка данных во внешний API DaData через POST-запрос к эндпоинту
       `suggest/address`, включая необходимые заголовки:
       - Content-Type: application/json
       - Accept: application/json
       - Authorization: Token <KEY>
    4. Получение ответа от DaData и возврат клиенту в формате JSON.

    Возвращает:
        JsonResponse: массив подсказок адресов от DaData.
                      Используется `safe=False`, т.к. DaData присылает список.

    Пример структуры входного JSON:
        {
            "query": "москва ленин"
        }

    Примечание:
        View не выполняет дополнительной обработки полученных подсказок,
        а полностью проксирует ответ DaData клиенту.
    """

    def post(self, request):
        token = settings.DADATA_API_KEY

        body = request.body.decode("utf-8")
        logger.debug(f'Получен POST-запрос в Dadata с телом: {body}')

        try:
            response = requests.post(
                "https://suggestions.dadata.ru/suggestions/api/4_1/rs/suggest/address",
                data=body,
                headers={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                    "Authorization": f"Token {token}"
                }
            )

            logger.info(
                f'Запрос к Dadata выполнен. Статус: {response.status_code}')

            return JsonResponse(response.json(), safe=False)
        except request.exceptions.RequestException as e:
            logger.error(f'Ошибка при запросе {e}')
            return JsonResponse(
                {'error': 'Ошибка соединения с Dadata'}
            )
        except Exception as e:
            logger.error(f'Непредвиденная ошибка {e}')
            return JsonResponse(
                {'error': 'Internal Server Error'},
            )
