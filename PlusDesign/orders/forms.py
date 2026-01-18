""""
Формы для приложения orders.

Содержит ModelForm `OrderForm`, основанную на модели `Order`
и используемую для создания заказа через пользовательскую форму.
Определяются пользовательские виджеты и стили для полей формы.
"""

from django import forms

from .models import Order


class OrderForm(forms.ModelForm):
    """
    Класс для создания пользовательской формы и
    определения виджетов и стилей для полей формы.
    """
    class Meta:
        model = Order
        fields = ('name', 'phone', 'location', 'email', 'message')
        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Ваше имя.'
                }
            ),
            'email': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Email'
                }
            ),
            'phone': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': '+7 (___) ___-__-__'
                }
            ),
            'location': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'id': 'location',
                    'placeholder': 'Ваш город / адрес'

                }
            ),
            'message': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Опишите заказ'
                }
            )
        }
