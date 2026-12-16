
from pathlib import Path
from sqlalchemy import select, func, text

from src.database import engine
from src.models import Base


def seed():
    path = Path(__file__).resolve().parents[1]
    sql = (path / "seed.sql").read_text(encoding="utf-8")

    with engine.begin() as connection:

        for table in Base.metadata.sorted_tables:
            count = connection.scalar(
                select(func.count()).select_from(table)
            )

            if count > 0:
                print("База вже містить дані")
                return

        for statement in sql.split(";"):
            statement = statement.strip()

            if statement and statement.lower() not in ("begin", "commit"):
                connection.execute(text(statement))

    print("Початкові дані додано")


if __name__ == "__main__":
    seed()
