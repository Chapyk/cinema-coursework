
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from src.database import Session
from src.models import Client, Movie, Screening, Seat, Order, Ticket


def create_order(clientid, screeningid, seatids):
    try:
        with Session.begin() as session:

            client = session.get(Client, clientid)

            if client is None:
                raise ValueError("Клієнта не знайдено")

            screening = session.get(Screening, screeningid)

            if screening is None:
                raise ValueError("Сеанс не знайдено")

            movie = session.get(Movie, screening.movieid)

            order = Order(
                clientid=clientid,
                status="pending"
            )

            session.add(order)
            session.flush()

            tickets = []

            for seatid in seatids:

                seat = session.get(Seat, seatid)

                if seat is None:
                    raise ValueError("Місце не знайдено")

                if seat.hallid != screening.hallid:
                    raise ValueError("Місце знаходиться в іншому залі")

                booked = session.execute(
                    select(Ticket.ticketid).where(
                        Ticket.seatid == seatid,
                        Ticket.screeningid == screeningid
                    )
                ).scalar_one_or_none()

                if booked is not None:
                    raise ValueError("Місце вже зайняте")

                ticket = Ticket(
                    orderid=order.orderid,
                    seatid=seatid,
                    screeningid=screeningid,
                    price=movie.baseprice
                )

                session.add(ticket)
                session.flush()

                tickets.append({
                    "ticketid": ticket.ticketid,
                    "seatid": seatid,
                    "screeningid": screeningid,
                    "price": ticket.price
                })

            return {
                "orderid": order.orderid,
                "clientid": clientid,
                "status": order.status,
                "movie": movie.title,
                "tickets": tickets,
                "total": sum(t["price"] for t in tickets)
            }

    except IntegrityError as error:
        raise ValueError(
            "Порушено обмеження цілісності БД"
        ) from error
