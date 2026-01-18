"""
Файл представлений приложения orders

Содержит следующие представления:
    - OrdersCreate - CBV на основе CreateView для создания заказа.
    - OrdersSuccessView - CBV на основе TemplateView для отображения
    успешного создания заявки.
"""

import logging

from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView

from .forms import OrderForm
from .models import Order

logger = logging.getLogger('PlusDesign')


class OrdersCreate(CreateView):
    """CBV для создания заявки."""
    model = Order
    form_class = OrderForm
    template_name = 'orders/order_form.html'
    success_url = reverse_lazy('orders:success')

    def form_valid(self, form):
        """Вызывается если форма прошла валидацию"""
        response = super().form_valid(form)
        logger.info(
            'Заявка успешно создана:'
            f'id - {self.object.id}, '
            f'Имя - {self.object.name}, '
            f'Телефон - {self.object.phone}, '
        )

        return response

    def form_invalid(self, form):
        """Вызывается если форма не прошла валидацию"""
        logger.error(
            'Форма не прошла валидацию. '
            f'Ошибка - {form.errors.as_json()}'
        )
        return super().form_invalid(form)
