
from pathlib import Path
from alembic import op

revision = "001"
down_revision = None


def upgrade():
    path = Path(__file__).resolve().parents[2]
    sql = (path / "migrations/001_initial_schema.sql").read_text(encoding="utf-8")

    for statement in sql.split(";"):
        if statement.strip():
            op.execute(statement)


def downgrade():
    op.drop_table("payment")
    op.drop_table("ticket")
    op.drop_table("ORDER")
    op.drop_table("screening")
    op.drop_table("movie_genre")
    op.drop_table("genre")
    op.drop_table("movie")
    op.drop_table("client")
    op.drop_table("seat")
    op.drop_table("hall")
