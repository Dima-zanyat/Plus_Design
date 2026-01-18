# PlusDesign — Индивидуальные дизайн-проекты

**PlusDesign** — это веб-приложение для демонстрации дизайнерских проектов и приема заказов на индивидуальные интерьерные решения. Проект создан как пет-проект для портфолио с использованием Django и современных веб-технологий.  

---

## 🚀 Функционал

- Список проектов с пагинацией
- Детальная страница проекта с галереей изображений
- Модальное окно для просмотра изображений
- Форма заказа дизайна с:
  - Имя, email, телефон
  - Автокомплит города и адреса через DaData API
  - Поле для описания заказа
- Логирование действий пользователя и ошибок
- API для подсказок адресов (с возможностью расширения до `api_v2`)
- Тесты с использованием pytest и фикстур Django

---

## 🛠 Технологии

- **Backend:** Django, Django CBV, REST API (DaData)
- **Frontend:** HTML, CSS (стиль Japandi), Bootstrap 5, JavaScript
- **Тестирование:** pytest, pytest-django
- **Логирование:** logging с записью в консоль и файл
- **Внешние сервисы:** DaData для автокомплита адресов
- **Дополнительно:** .env для хранения API-ключей и секретов  

---

## 📦 Установка

1. Клонируйте репозиторий:  
```bash
git clone https://github.com/<ваш_логин>/PlusDesign.git
cd PlusDesign
```
2. Создайте виртуальное окружение и активируйте его:
```bash
python -m venv venv
source venv/bin/activate      # Linux / macOS
venv\Scripts\activate       #Windows
```
3. Установите зависимости
```bash
pip install -r requirements.txt
```
4. Создайте файл .env и добавьте ключи:
DADATA_API_KEY=ваш_ключ
SECRET_KEY=секретный_ключ_для_django
DEBUG=True
5. Выполните миграции 
```bash
python manage.py migrate
```
6. Создайте суперпользователя (для админки):
```bash
python manage.py createsuperuser
```
7. Запустите локальный сервер
```bash
python manage.py runserver
```

## Pytest

###Тестирование
```bash
pytest
```
## Стукрутра проекта

PET_PROJECT/
├── pytest.ini
├── README.md
├── requirements.txt
└── Plus_Design/         # Django-проект
    │
    ├── db.sqlite3
    ├── manage.py
    ├── PD_logger.log
    │
    ├── PlusDesign/      # конфигурация Django
    │   ├── settings.py
    │   ├── urls.py
    │   ├── asgi.py
    │   ├── wsgi.py
    │   └── __init__.py
    │
    ├── api_dadata/      # приложение для работы с внешним API Dadata
    │   ├── urls.py
    │   ├── views.py
    │   ├── apps.py
    │   ├── migrations/
    │   └── __init__.py
    │
    ├── blog/            # заготовка блога
    │   ├── apps.py
    │   └── migrations/
    │
    ├── main/            # главное приложение (главная, контакты, услуги)
    │   ├── urls.py
    │   ├── apps.py
    │   ├── migrations/
    │   └── __init__.py
    │
    ├── orders/          # заказ с формой и email-уведомлениями
    │   ├── admin.py
    │   ├── models.py
    │   ├── forms.py
    │   ├── urls.py
    │   ├── views.py
    │   ├── migrations/
    │   └── __init__.py
    │
    ├── projects/        # проекты и галерея изображений
    │   ├── admin.py
    │   ├── models.py
    │   ├── constant.py
    │   ├── urls.py
    │   ├── views.py
    │   ├── migrations/
    │   └── __init__.py
    │
    ├── users/           # пользовательские модели
    │   ├── models.py
    │   ├── apps.py
    │   ├── migrations/
    │   └── __init__.py
    │
    ├── reviews/         # отзывы (заготовка)
    │   ├── apps.py
    │   ├── migrations/
    │   └── __init__.py
    │
    ├── media/           # загружаемые файлы пользователей
    │   ├── avatars/
    │   ├── products/
    │   └── projects/
    │
    ├── static/          # статические файлы проекта
    │   ├── bootstrap/
    │   ├── css/
    │   └── js/
    │
    ├── templates/       # HTML-шаблоны
    │   ├── base.html
    │   ├── includes/
    │   ├── main/
    │   ├── orders/
    │   ├── pages/
    │   └── projects/
    │
    └── tests/           # pytest-тесты
        ├── conftest.py
        ├── test_content.py
        ├── test_dadata.py
        ├── test_routes.py
        └── __init__.py
