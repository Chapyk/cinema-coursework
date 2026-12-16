
from src.repositories import create_order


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
