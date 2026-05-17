# Интернет-магазин одежды

## О проекте
Интернет-магазин на Django с REST API на FastAPI.
Всё завернуто в Docker и поднимается одной командой.

## Технологии
- Python 3.12
- Django 6.0
- FastAPI
- PostgreSQL
- Docker / Docker Compose
- HTML/CSS

## Функционал
- Каталог товаров
- Корзина (добавление, удаление, изменение количества)
- Оформление заказа
- Регистрация и авторизация
- REST API для товаров (FastAPI)(базовый)
- Админ-панель Django
- Unit-тесты(базовые)

## Запуск проекта



```bash
# Клонировать репозиторий
git clone https://github.com/ваш_логин/internet_market.git

# Перейти в папку проекта
cd internet_market

# Запустить Docker
docker-compose up -d --build

# Применить миграции
docker-compose exec web python manage.py migrate

# Создать суперпользователя
docker-compose exec web python manage.py createsuperuser

# Доступные адреса
Магазин: http://localhost:8000

Админка: http://localhost:8000/admin

API товаров: http://localhost:8001/products

Документация API: http://localhost:8001/docs