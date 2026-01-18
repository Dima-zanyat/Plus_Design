"""
Маршруты приложения projects
Список маршрутов:
    - '' Список проектов
    - '<int:pk>/<slug:slug>/' Детальное описание проекта
"""

from django.urls import path

from .views import ProjectDetailView, ProjectListView

app_name = 'projects'

urlpatterns = [
    path('', ProjectListView.as_view(), name='list'),
    path('<int:pk>/<slug:slug>/', ProjectDetailView.as_view(), name='detail')
]
