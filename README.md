
# Система бронювання квитків у кінотеатрі

Курсова робота з дисципліни «Бази даних».

Автор: Круковський Володимир Шон Ігорович ІМ-51

## Опис проєкту

Проєкт призначений для роботи з базою даних кінотеатру.
Він дозволяє створювати замовлення на квитки, оплачувати,
скасовувати та видаляти замовлення, переглядати фільми
та сеанси, а також отримувати статистику продажів.

База даних складається з 10 пов'язаних таблиць.

## Використані технології

- Python 3.13 (Docker)
- PostgreSQL 18
- SQLAlchemy 2.0
- Psycopg 3
- Alembic 1.x
- Pytest 9.x
- Pytest-cov
- Docker та Docker Compose

## Реалізований функціонал

1. Створення замовлення з декількома квитками (INSERT).
2. Оплата та скасування замовлення (UPDATE).
3. Видалення скасованого замовлення (DELETE).
4. Пошук фільмів за назвою з пагінацією (SELECT).
5. Перегляд сеансів обраного фільму (SELECT).
6. Аналітичний звіт про продажі квитків.

Для створення та оновлення замовлень використовуються
транзакції. При виникненні помилки зміни скасовуються.

Для оновлення та видалення замовлень використовується
песимістичне блокування SELECT FOR UPDATE.

## Структура проєкту

- src/database.py — підключення до бази даних.
- src/models.py — ORM-моделі таблиць.
- src/repositories.py — операції з базою даних.
- src/services.py — бізнес-логіка та валідація.
- migrations/ — SQL-міграції.
- alembic/ — автоматичні міграції.
- tests/ — інтеграційні та модульні тести.
- scripts/ — заповнення БД та демонстрація функціоналу.
- docker/ — ініціалізація тестової бази.
- docs/ — документація та ER-діаграма.
- seed.sql — початкові дані.
- requirements.txt — залежності Python.
- Dockerfile — збірка застосунку.
- docker-compose.yml — налаштування контейнерів.

## Запуск проєкту

Для запуску необхідно встановити Git та Docker Desktop.

### 1. Клонування репозиторію

```bash
git clone https://github.com/Chapyk/cinema-coursework.git
cd cinema-coursework
```

### 2. Налаштування середовища

Створити файл .env на основі .env.example.

Для Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Для Linux:

```bash
cp .env.example .env
```

У файлі .env необхідно вказати пароль DB_PASSWORD.

### 3. Запуск PostgreSQL та збірка застосунку

```bash
docker compose up --build -d db
docker compose build app
```

### 4. Виконання міграцій

```bash
docker compose run --rm app python -m alembic upgrade head
```

### 5. Заповнення бази даних

```bash
docker compose run --rm app python -m scripts.seed
```

### 6. Демонстрація функціоналу

```bash
docker compose run --rm app python -m scripts.demo
```

Скрипт демонструє всі шість основних сценаріїв
на початкових тестових даних.

## Тестування

Для тестування використовується окрема база даних
cinema_migration_test.

Перед запуском тестів необхідно виконати міграції:

```bash
docker compose run --rm -e DB_NAME=cinema_migration_test app python -m alembic upgrade head
```

Запуск усіх тестів:

```bash
docker compose run --rm -e DB_NAME=cinema_migration_test app python -m pytest tests -v
```

Запуск інтеграційних тестів:

```bash
docker compose run --rm -e DB_NAME=cinema_migration_test app python -m pytest tests/test_integration.py -v
```

Запуск модульних тестів:

```bash
docker compose run --rm app python -m pytest tests/test_validation.py -v
```

Перевірка покриття коду:

```bash
docker compose run --rm -e DB_NAME=cinema_migration_test app python -m pytest tests --cov=src.services --cov=src.repositories --cov-report=term-missing --cov-fail-under=70
```

Реалізовано 37 автоматизованих тестів:

- 14 інтеграційних;
- 23 модульних.

Усі 37 тестів успішно пройдено.

## Приклад результату аналітичного запиту

| Фільм | Продано квитків | Дохід, грн |
|---|---:|---:|
| Залаштунки | 3 | 750.00 |
| Бійцівський клуб | 1 | 200.00 |

## Зупинка контейнерів

```bash
docker compose down
```

Дані PostgreSQL зберігаються у Docker volume.

## ER-діаграма

![ER-діаграма](docs/diagram.png)

## Документація

- [Структура бази даних](docs/schema.md)
- [Опис SQL-запитів](docs/queries.md)

## Обмеження проєкту

Проєкт реалізований як backend-застосунок без графічного
інтерфейсу. Оплата є симуляцією, без підключення
до реальної платіжної системи.

## Використання ШІ

Під час виконання курсової роботи використовувався
ChatGPT для допомоги з написанням коду, пояснення
SQL-запитів, налаштування Docker та виправлення помилок.
