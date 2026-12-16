
from pathlib import Path
from alembic import op

revision = "002"
down_revision = "001"


def upgrade():
    path = Path(__file__).resolve().parents[2]
    sql = (path / "migrations/002_coursework.sql").read_text(encoding="utf-8")

    for statement in sql.split(";"):
        if statement.strip():
            op.execute(statement)


def downgrade():
    op.execute("drop index idx_screening_movie")
    op.execute("drop index idx_ticket_order")
    op.execute("drop index idx_order_client")

    op.execute("alter table ticket drop constraint ticket_orderid_fkey")

    op.execute("""
        alter table ticket
        add foreign key (orderid)
        references "ORDER"(orderid)
    """)

    op.execute("""
        alter table seat
        drop constraint seat_hallid_rownumber_seatnumber_key
    """)

    op.execute("alter table ticket drop column price")
    op.execute('alter table "ORDER" drop column status')
