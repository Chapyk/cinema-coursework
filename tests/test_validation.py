
import pytest

from src.services import (
    book_tickets,
    change_order_status,
    remove_order,
    find_movies,
    list_screenings,
    sales_report
)


@pytest.mark.parametrize("clientid, screeningid, seatids", [
    (0, 1, [1]),
    (1, 0, [1]),
    (1, 1, []),
    (1, 1, (1, 2)),
    (1, 1, [0]),
    (1, 1, [True]),
    (1, 1, [1, 1])
])
def test_invalid_booking(clientid, screeningid, seatids):
    with pytest.raises(ValueError):
        book_tickets(clientid, screeningid, seatids)


@pytest.mark.parametrize("orderid, status, paymentmethod", [
    (0, "paid", "Cash"),
    (1, "unknown", "Cash"),
    (1, "paid", ""),
    (1, "paid", "a" * 51),
    (1, "paid", None)
])
def test_invalid_update(orderid, status, paymentmethod):
    with pytest.raises(ValueError):
        change_order_status(orderid, status, paymentmethod)


def test_invalid_delete():
    with pytest.raises(ValueError):
        remove_order(0)


@pytest.mark.parametrize("title, limit, offset", [
    (None, 10, 0),
    ("Матриця", 0, 0),
    ("Матриця", 10, -1)
])
def test_invalid_search(title, limit, offset):
    with pytest.raises(ValueError):
        find_movies(title, limit, offset)


@pytest.mark.parametrize("movieid, limit, offset", [
    (0, 10, 0),
    (1, 0, 0),
    (1, 10, -1)
])
def test_invalid_screenings(movieid, limit, offset):
    with pytest.raises(ValueError):
        list_screenings(movieid, limit, offset)


@pytest.mark.parametrize("min_revenue", [
    -1,
    "500",
    float("inf"),
    float("nan")
])
def test_invalid_revenue(min_revenue):
    with pytest.raises(ValueError):
        sales_report(min_revenue)
