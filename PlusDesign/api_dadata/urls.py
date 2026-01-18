"""Файл урлов api_dadata."""

from django.urls import path

from . import views

app_name = 'dadata_api'

urlpatterns = [
    path("address/",
         views.DaDataAdressView.as_view(),
         name="dadata-address",
         ),
]
