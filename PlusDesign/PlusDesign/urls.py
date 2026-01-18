"""
Основной маршрутизатор проекта PlusDesign.

Этот модуль определяет корневые URL-маршруты проекта и подключает
URL-конфигурации из других приложений с помощью функции include().
Подключенные пространства маршрутов:
    - ''              → main (главные страницы: homepage, contact, service)
    - 'projects/'     → projects (страницы проектов)
    - 'orders/'       → orders (форма оформления заказа)
    - 'admin/'        → административная панель Django
    - 'api/dadata/'   → api_dadata (прокси-обработчик запросов к DaData API)

В режиме DEBUG дополнительно обрабатываются статические медиа-файлы.
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('', include('main.urls', namespace='main')),
    path('projects/', include('projects.urls', namespace='projects')),
    path('orders/', include('orders.urls', namespace='orders')),
    path('admin/', admin.site.urls),
    path("api/dadata/", include('api_dadata.urls', namespace='dadata_api')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)
