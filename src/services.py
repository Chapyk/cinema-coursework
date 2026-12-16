from src.repositories import (
    create_order,
    update_order_status,
    delete_order,
    search_movies,
    get_screenings,
    get_sales_report
)

def book_tickets(clientid, screeningid, seatids):

    if type(clientid) is not int or clientid <= 0:
        raise ValueError("Некоректний ID клієнта")

    if type(screeningid) is not int or screeningid <= 0:
        raise ValueError("Некоректний ID сеансу")

    if not isinstance(seatids, list) or not seatids:
        raise ValueError("Необхідно обрати місця")

    for seatid in seatids:
        if type(seatid) is not int or seatid <= 0:
            raise ValueError("Некоректний ID місця")

    if len(seatids) != len(set(seatids)):
        raise ValueError("Місця не можуть повторюватися")

    return create_order(clientid, screeningid, sorted(seatids))


def change_order_status(orderid, status, paymentmethod="Cash"):

    if type(orderid) is not int or orderid <= 0:
        raise ValueError("Некоректний ID замовлення")

    if status not in ("paid", "cancelled"):
        raise ValueError("Некоректний статус")

    if status == "paid":
        if not isinstance(paymentmethod, str) or not paymentmethod.strip():
            raise ValueError("Необхідно вказати спосіб оплати")

        if len(paymentmethod) > 50:
            raise ValueError("Некоректний спосіб оплати")

    return update_order_status(orderid, status, paymentmethod)


def remove_order(orderid):

    if type(orderid) is not int or orderid <= 0:
        raise ValueError("Некоректний ID замовлення")

    return delete_order(orderid)


def validate_pagination(limit, offset):

    if type(limit) is not int or limit <= 0:
        raise ValueError("Некоректний limit")

    if type(offset) is not int or offset < 0:
        raise ValueError("Некоректний offset")


def find_movies(title="", limit=10, offset=0):

    if not isinstance(title, str):
        raise ValueError("Некоректна назва фільму")

    validate_pagination(limit, offset)

    return search_movies(title.strip(), limit, offset)


def list_screenings(movieid, limit=10, offset=0):

    if type(movieid) is not int or movieid <= 0:
        raise ValueError("Некоректний ID фільму")

    validate_pagination(limit, offset)

    return get_screenings(movieid, limit, offset)


def sales_report(min_revenue=0):

    if type(min_revenue) not in (int, float):
        raise ValueError("Некоректна сума доходу")

    if not 0 <= min_revenue < float("inf"):
        raise ValueError("Некоректна сума доходу")

    return get_sales_report(min_revenue)
