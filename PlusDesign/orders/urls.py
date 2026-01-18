""""
Маршруты приложения orders.

Этот модуль содржит набор url-адресов для страниц создания заявки.

Список маршрутов:
    - 'create/' - Страница для создания заявки
    - 'success/' - страница успешной отправки заявки
"""


from django.urls import path
from django.views.generic import TemplateView

from . import views

app_name = 'orders'

urlpatterns = [
    path('create/', views.OrdersCreate.as_view(), name='create'),
    path('success/', TemplateView.as_view(
        template_name='orders/success.html'
    ), name='success'),
]
