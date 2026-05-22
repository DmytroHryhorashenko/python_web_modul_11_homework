# Домашнє завдання #11 — Contacts REST API

REST API для зберігання та управління контактами на базі **FastAPI**, **SQLAlchemy** та **PostgreSQL**.

## Можливості

- **CRUD**: створення, читання, оновлення та видалення контактів
- **Поля контакту**: ім'я, прізвище, email, телефон, день народження, додаткові дані (необов'язково)
- **Пошук**: параметр `q` — пошук за ім'ям, прізвищем або email
- **Дні народження**: список контактів з ДН на найближчі 7 днів
- **Документація API**: Swagger UI (`/docs`) та ReDoc (`/redoc`)

## Швидкий старт

### 1. PostgreSQL (Docker)

```bash
docker compose up -d
```

### 2. Віртуальне середовище та залежності

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Налаштування

Скопіюйте `.env.example` у `.env` і за потреби змініть `DATABASE_URL`:

```bash
copy .env.example .env
```

### 4. Запуск API

```bash
uvicorn app.main:app --reload
```

API: http://127.0.0.1:8000  
Документація: http://127.0.0.1:8000/docs

## Ендпоінти

| Метод  | Шлях                         | Опис                                      |
|--------|------------------------------|-------------------------------------------|
| POST   | `/contacts/`                 | Створити контакт                          |
| GET    | `/contacts/`                 | Список контактів (`?q=` для пошуку)       |
| GET    | `/contacts/birthdays/upcoming` | ДН на найближчі 7 днів                  |
| GET    | `/contacts/{id}`             | Один контакт                              |
| PUT    | `/contacts/{id}`             | Оновити контакт                           |
| DELETE | `/contacts/{id}`             | Видалити контакт                          |

### Приклад створення контакту

```bash
curl -X POST "http://127.0.0.1:8000/contacts/" ^
  -H "Content-Type: application/json" ^
  -d "{\"first_name\":\"Іван\",\"last_name\":\"Петренко\",\"email\":\"ivan@example.com\",\"phone\":\"+380501234567\",\"birthday\":\"1990-05-22\",\"additional_data\":\"Колега\"}"
```

### Приклад пошуку

```bash
curl "http://127.0.0.1:8000/contacts/?q=Петренко"
```

## Структура проєкту

```
app/
  config.py      # налаштування (DATABASE_URL)
  database.py    # підключення SQLAlchemy
  models.py      # модель Contact
  schemas.py     # Pydantic-схеми
  crud.py        # операції з БД
  main.py        # точка входу FastAPI
  routers/
    contacts.py  # маршрути API
```

## Технології

- FastAPI
- SQLAlchemy 2.x
- PostgreSQL
- Pydantic v2 (валідація, EmailStr)
