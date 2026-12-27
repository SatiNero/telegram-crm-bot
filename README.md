# Telegram CRM Bot

[🇷🇺 Русская версия](README.ru.md)

A Telegram CRM bot for small businesses: manage clients and orders directly from Telegram.

## Tech Stack

- **Python 3.11** — backend language
- **FastAPI** — REST API framework
- **SQLAlchemy 2.0** — ORM (Object-Relational Mapping)
- **PostgreSQL 16** — database
- **n8n** — workflow automation
- **Docker + Docker Compose** — containerization
- **Pydantic** — data validation
- **Telegram Bot API** — user interface

## Architecture

```
Telegram → n8n → FastAPI → PostgreSQL
```

- **Telegram** — user interface
- **n8n** — receives commands, parses them, routes requests to the API
- **FastAPI** — business logic, validation, CRUD operations
- **PostgreSQL** — data storage

## Features

### Clients
- List all clients
- Add a client via Telegram (`/client <name>, <car>`)
- Update a client's car
- Delete a client

### Orders
- Create an order for a client
- List all orders with client names
- List orders of a specific client
- Update an order
- Delete an order

## Quick Start

### Prerequisites
- Docker Desktop (with WSL 2 on Windows)
- Git

### Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/SatiNero/telegram-crm-bot.git
   cd telegram-crm-bot
   ```

2. **Create `.env` from the example**
   ```bash
   cp .env.example .env
   ```

3. **Edit `.env`** and set your own values:
   - `DB_PASSWORD` — a password for PostgreSQL
   - `N8N_ENCRYPTION_KEY` — any random string

4. **Start the stack**
   ```bash
   docker compose up -d --build
   ```

5. **Create database tables**
   ```bash
   docker compose exec fastapi python -m src.create_tables
   ```

6. **Verify the API is running**
   Open Swagger UI: http://localhost:8000/docs
   
   Try **GET /clients** — it should return `[]` on a fresh database.

7. **Import n8n workflow**
   - Open n8n: http://localhost:5678
   - Go to **Workflows → Import from File**
   - Select `n8n/workflow.json`
   - Configure your Telegram Bot credentials

## API Endpoints

### Clients

| Method | URL | Description |
|---|---|---|
| POST | `/register` | Create a client |
| GET | `/clients` | List all clients |
| GET | `/clients/{id}` | Get a client by ID |
| PUT | `/clients/{id}` | Update a client's car |
| DELETE | `/clients/{id}` | Delete a client |
| GET | `/clients/{id}/orders` | Get a client's orders |

### Orders

| Method | URL | Description |
|---|---|---|
| POST | `/orders` | Create an order |
| GET | `/orders` | List all orders |
| GET | `/orders/{id}` | Get an order by ID |
| PUT | `/orders/{id}` | Update an order |
| DELETE | `/orders/{id}` | Delete an order |

## Bot Commands

### Clients
- `/client list` — list all clients
- `/client <name>, <car>` — add a client
- `/client delete <id>` — delete a client
- `/client update <id> <car>` — update a client's car

### Orders
- `/order <client_id>, <product_name>, <price>` — add an order
- `/order list` — list all orders
- `/order client <id>` — list a client's orders
- `/order update <id> <price> <product_name>` — update an order
- `/order delete <id>` — delete an order

## Project Structure

```
telegram-crm-bot/
├── api.py                  # FastAPI entry point
├── requirements.txt        # Python dependencies
├── Dockerfile              # Image build instructions
├── docker-compose.yml      # Multi-container setup
├── .env.example            # Environment template
├── .gitignore
├── src/
│   ├── database.py         # Engine + SessionLocal
│   ├── models.py           # SQLAlchemy models
│   ├── crud.py             # Database operations
│   ├── schemas.py          # Pydantic schemas
│   ├── create_tables.py    # Table creation script
│   └── __init__.py
└── n8n/
    └── workflow.json       # n8n workflow export
```

## What Could Be Improved

- [ ] Pydantic validation (`Field(min_length=1)`, `ge=0`)
- [ ] Tests with `pytest` + `TestClient`
- [ ] Alembic migrations
- [ ] Logging via `logging` instead of `print`
- [ ] Authentication (API-key / JWT)
- [ ] Inline buttons in Telegram (`callback_query`)
- [ ] AI integration (natural language parsing)
- [ ] CI/CD with GitHub Actions

## License

MIT