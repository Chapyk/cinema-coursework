from pathlib import Path

import pytest
from sqlalchemy import text
from src.database import engine


def clear_database(connection):
    connection.execute(text("""
        truncate table
            payment, ticket, "ORDER", screening,
            movie_genre, genre, movie, client, seat, hall
        restart identity
    """))


@pytest.fixture
def db():
    if engine.url.database != "cinema_migration_test":
        pytest.fail("Тести можна запускати лише в тестовій БД")

    path = Path(__file__).resolve().parents[1]
    sql = (path / "seed.sql").read_text(encoding="utf-8")

    with engine.begin() as connection:
        name = connection.execute(
            text("select current_database()")
        ).scalar()

        if name != "cinema_migration_test":
            pytest.fail("Некоректна тестова база")

        clear_database(connection)

        for statement in sql.split(";"):
            statement = statement.strip()

            if statement and statement.lower() not in ("begin", "commit"):
                connection.execute(text(statement))

    yield

    with engine.begin() as connection:
        clear_database(connection)
