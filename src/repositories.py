from sqlalchemy import select, func
from sqlalchemy.exc import IntegrityError

from src.database import Session
from src.models import Client, Movie, Screening, Seat, Order, Ticket, Payment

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

def update_order_status(orderid, status, paymentmethod):
    with Session.begin() as session:

        order = session.execute(
            select(Order)
            .where(Order.orderid == orderid)
            .with_for_update()
        ).scalar_one_or_none()

        if order is None:
            raise ValueError("Замовлення не знайдено")

        if order.status != "pending":
            raise ValueError("Замовлення вже оплачене або скасоване")

        tickets = session.execute(
            select(Ticket).where(Ticket.orderid == orderid)
        ).scalars().all()

        if status == "paid":

            total = sum(ticket.price for ticket in tickets)

            if total <= 0:
                raise ValueError("Некоректна сума замовлення")

            payment = Payment(
                orderid=orderid,
                amount=total,
                paymentmethod=paymentmethod
            )

            session.add(payment)

        elif status == "cancelled":

            for ticket in tickets:
                session.delete(ticket)

        order.status = status

        session.flush()

        return {
            "orderid": order.orderid,
            "status": order.status
        }


def delete_order(orderid):
    with Session.begin() as session:

        order = session.execute(
            select(Order)
            .where(Order.orderid == orderid)
            .with_for_update()
        ).scalar_one_or_none()

        if order is None:
            raise ValueError("Замовлення не знайдено")

        if order.status != "cancelled":
            raise ValueError("Видаляти можна лише скасовані замовлення")

        payment = session.execute(
            select(Payment.paymentid)
            .where(Payment.orderid == orderid)
            .limit(1)
        ).scalar_one_or_none()

        if payment is not None:
            raise ValueError("Замовлення має пов'язані платежі")

        session.delete(order)

        return {
            "orderid": orderid,
            "deleted": True
        }


def search_movies(title, limit, offset):
    with Session() as session:

        movies = session.execute(
            select(Movie)
            .where(Movie.title.ilike(f"%{title}%"))
            .order_by(Movie.baseprice, Movie.movieid)
            .limit(limit)
            .offset(offset)
        ).scalars().all()

        return [
            {
                "movieid": movie.movieid,
                "title": movie.title,
                "releaseyear": movie.releaseyear,
                "baseprice": movie.baseprice
            }
            for movie in movies
        ]


def get_screenings(movieid, limit, offset):
    with Session() as session:

        rows = session.execute(
            select(
                Screening.screeningid,
                Movie.title,
                Screening.hallid,
                Screening.showtime
            )
            .join(Movie, Screening.movieid == Movie.movieid)
            .where(Screening.movieid == movieid)
            .order_by(Screening.showtime, Screening.screeningid)
            .limit(limit)
            .offset(offset)
        ).all()

        return [
            {
                "screeningid": row.screeningid,
                "movie": row.title,
                "hallid": row.hallid,
                "showtime": row.showtime
            }
            for row in rows
        ]


def get_sales_report(min_revenue):
    with Session() as session:

        rows = session.execute(
            select(
                Movie.movieid,
                Movie.title,
                func.count(Ticket.ticketid).label("tickets_sold"),
                func.sum(Ticket.price).label("revenue")
            )
            .join(Screening, Movie.movieid == Screening.movieid)
            .join(Ticket, Screening.screeningid == Ticket.screeningid)
            .join(Order, Ticket.orderid == Order.orderid)
            .where(Order.status == "paid")
            .group_by(Movie.movieid, Movie.title)
            .having(func.sum(Ticket.price) >= min_revenue)
            .order_by(func.sum(Ticket.price).desc(), Movie.movieid)
        ).all()

        return [
            {
                "movieid": row.movieid,
                "title": row.title,
                "tickets_sold": row.tickets_sold,
                "revenue": row.revenue
            }
            for row in rows
        ]
