"""
Маршруты приложения main.

Этот модуль содержит набор url-адресов для основных статических страниц сайта.
Каждая страница реализована классом TemplateView.

Список маршрутов:
     '' - Главная страница сайта
     'contact/' - Контактная информация
     'service/' - Страница с описанием услуг.

"""
from django.urls import path
from django.views.generic import TemplateView

app_name = 'main'

urlpatterns = [
    path(
        '',
        TemplateView.as_view(
            template_name="main/index.html"
        ), name='homepage'
    ),
    path(
        'contact/',
        TemplateView.as_view(
            template_name="main/contact.html"
        ),
        name='contact'
    ),
    path(
        'service/',
        TemplateView.as_view(
            template_name="main/service.html"
        ),
        name='service'
    )
]
