# Telegram CRM Bot

[🇬🇧 English version](README.md)

Telegram CRM-бот для малого бизнеса: управление клиентами и заказами прямо из Telegram.

## Стек технологий

- **Python 3.11** — язык бэкенда
- **FastAPI** — фреймворк для REST API
- **SQLAlchemy 2.0** — ORM (объектно-реляционное отображение)
- **PostgreSQL 16** — база данных
- **n8n** — автоматизация процессов
- **Docker + Docker Compose** — контейнеризация
- **Pydantic** — валидация данных
- **Telegram Bot API** — интерфейс пользователя

## Архитектура

```
Telegram → n8n → FastAPI → PostgreSQL
```

- **Telegram** — пользовательский интерфейс
- **n8n** — принимает команды, парсит их и маршрутизирует запросы в API
- **FastAPI** — бизнес-логика, валидация, CRUD-операции
- **PostgreSQL** — хранилище данных

## Возможности

### Клиенты
- Просмотр всех клиентов
- Добавление клиента через Telegram (`/client <Имя>, <Машина>`)
- Обновление машины клиента
- Удаление клиента

### Заказы
- Создание заказа для клиента
- Просмотр всех заказов с именами клиентов
- Просмотр заказов конкретного клиента
- Обновление заказа
- Удаление заказа

## Быстрый старт

### Требования
- Docker Desktop (на Windows — с WSL 2)
- Git

### Шаги

1. **Клонируйте репозиторий**
   ```bash
   git clone https://github.com/SatiNero/telegram-crm-bot.git
   cd telegram-crm-bot
   ```

2. **Создайте `.env` из шаблона**
   ```bash
   cp .env.example .env
   ```

3. **Отредактируйте `.env`** и укажите свои значения:
   - `DB_PASSWORD` — пароль для PostgreSQL
   - `N8N_ENCRYPTION_KEY` — любая случайная строка

4. **Запустите стек**
   ```bash
   docker compose up -d --build
   ```

5. **Создайте таблицы в базе данных**
   ```bash
   docker compose exec fastapi python -m src.create_tables
   ```

6. **Проверьте, что API работает**
   Откройте Swagger UI: http://localhost:8000/docs
   
   Вызовите **GET /clients** — на свежей базе должен вернуться пустой список `[]`.

7. **Импортируйте workflow в n8n**
   - Откройте n8n: http://localhost:5678
   - Перейдите в **Workflows → Import from File**
   - Выберите `n8n/workflow.json`
   - Настройте credentials Telegram-бота

## Эндпоинты API

### Клиенты

| Метод | URL | Описание |
|---|---|---|
| POST | `/register` | Создать клиента |
| GET | `/clients` | Список всех клиентов |
| GET | `/clients/{id}` | Получить клиента по ID |
| PUT | `/clients/{id}` | Обновить машину клиента |
| DELETE | `/clients/{id}` | Удалить клиента |
| GET | `/clients/{id}/orders` | Заказы клиента |

### Заказы

| Метод | URL | Описание |
|---|---|---|
| POST | `/orders` | Создать заказ |
| GET | `/orders` | Список всех заказов |
| GET | `/orders/{id}` | Получить заказ по ID |
| PUT | `/orders/{id}` | Обновить заказ |
| DELETE | `/orders/{id}` | Удалить заказ |

## Команды бота

### Клиенты
- `/client list` — список всех клиентов
- `/client <Имя>, <Машина>` — добавить клиента
- `/client delete <id>` — удалить клиента
- `/client update <id> <car>` — обновить машину клиента

### Заказы
- `/order <client_id>, <product_name>, <price>` — добавить заказ
- `/order list` — список всех заказов
- `/order client <id>` — заказы клиента
- `/order update <id> <price> <product_name>` — обновить заказ
- `/order delete <id>` — удалить заказ

## Структура проекта

```
telegram-crm-bot/
├── api.py                  # Точка входа FastAPI
├── requirements.txt        # Зависимости Python
├── Dockerfile              # Инструкция сборки образа
├── docker-compose.yml      # Конфигурация стека контейнеров
├── .env.example            # Шаблон переменных окружения
├── .gitignore
├── src/
│   ├── database.py         # Engine + SessionLocal
│   ├── models.py           # Модели SQLAlchemy
│   ├── crud.py             # Операции с базой данных
│   ├── schemas.py          # Схемы Pydantic
│   ├── create_tables.py    # Скрипт создания таблиц
│   └── __init__.py
└── n8n/
    └── workflow.json       # Экспорт workflow n8n
```

## Что можно улучшить

- [ ] Валидация Pydantic (`Field(min_length=1)`, `ge=0`)
- [ ] Тесты через `pytest` + `TestClient`
- [ ] Миграции Alembic
- [ ] Логирование через `logging` вместо `print`
- [ ] Авторизация (API-key / JWT)
- [ ] Inline-кнопки в Telegram (`callback_query`)
- [ ] AI-интеграция (парсинг естественного языка)
- [ ] CI/CD через GitHub Actions

## Лицензия

MIT
