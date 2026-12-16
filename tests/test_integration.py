import pytest
from sqlalchemy import select, func

from src.database import Session
from src.models import Order, Ticket, Payment

from src.services import (
    book_tickets,
    change_order_status,
    remove_order,
    find_movies,
    list_screenings,
    sales_report
)

pytestmark = pytest.mark.usefixtures("db")


def test_create_order():
    result = book_tickets(1, 4, [5, 6])

    assert result["status"] == "pending"
    assert len(result["tickets"]) == 2
    assert result["total"] == 500


def test_rollback():
    with pytest.raises(ValueError, match="Місце вже зайняте"):
        book_tickets(1, 4, [1, 2])

    with Session() as session:
        orders = session.scalar(
            select(func.count()).select_from(Order)
        )

        tickets = session.scalar(
            select(func.count()).select_from(Ticket)
        )

        assert orders == 3
        assert tickets == 5


def test_wrong_hall():
    with pytest.raises(ValueError, match="Місце знаходиться в іншому залі"):
        book_tickets(1, 1, [3])


def test_pay_order():
    result = change_order_status(3, "paid")

    assert result["status"] == "paid"

    with Session() as session:
        payment = session.execute(
            select(Payment).where(Payment.orderid == 3)
        ).scalar_one()

        assert payment.amount == 180


def test_cancel_order():
    result = change_order_status(3, "cancelled")

    assert result["status"] == "cancelled"

    with Session() as session:
        tickets = session.execute(
            select(Ticket).where(Ticket.orderid == 3)
        ).scalars().all()

        assert len(tickets) == 0

    result = book_tickets(1, 3, [4])

    assert len(result["tickets"]) == 1


def test_repeat_payment():
    with pytest.raises(ValueError):
        change_order_status(1, "paid")


def test_delete_order():
    change_order_status(3, "cancelled")

    result = remove_order(3)

    assert result["deleted"] is True

    with Session() as session:
        assert session.get(Order, 3) is None


def test_cascade_delete():
    with Session.begin() as session:
        order = session.get(Order, 3)
        order.status = "cancelled"

    remove_order(3)

    with Session() as session:
        tickets = session.execute(
            select(Ticket).where(Ticket.orderid == 3)
        ).scalars().all()

        assert len(tickets) == 0


def test_delete_paid_order():
    with pytest.raises(ValueError):
        remove_order(1)


def test_search_movies():
    result = find_movies("матриця")

    assert len(result) == 1
    assert result[0]["title"] == "Матриця"


def test_pagination():
    result = find_movies("", 2, 0)

    assert len(result) == 2
    assert result[0]["baseprice"] == 180
    assert result[1]["baseprice"] == 200


def test_screenings():
    result = list_screenings(1)

    assert len(result) == 2
    assert result[0]["screeningid"] == 1
    assert result[1]["screeningid"] == 4


def test_sales_report():
    result = sales_report()

    assert len(result) == 2
    assert result[0]["title"] == "Залаштунки"
    assert result[0]["tickets_sold"] == 3
    assert result[0]["revenue"] == 750
    assert result[1]["revenue"] == 200


def test_sales_filter():
    result = sales_report(500)

    assert len(result) == 1
    assert result[0]["title"] == "Залаштунки"
