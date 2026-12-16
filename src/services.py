from src.repositories import create_order, update_order_status, delete_order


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
