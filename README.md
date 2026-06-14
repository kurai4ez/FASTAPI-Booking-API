# Booking Service

Backend сервис бронирования комнат на FastAPI.

## Стек

- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- JWT Authentication
- Refresh Tokens
- Redis
- Celery
- Docker

## Возможности

- Регистрация и авторизация
- JWT Access + Refresh Tokens
- Создание бронирований
- Проверка пересечения временных слотов
- Поиск свободных комнат
- Email уведомления через Celery



## Запуск

```bash
docker-compose up --build
```

Приложение будет доступно:

http://localhost:8000/docs