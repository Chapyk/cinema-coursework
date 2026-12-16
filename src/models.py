
from sqlalchemy import (
    Column, Integer, String, Numeric, DateTime,
    ForeignKey, UniqueConstraint, CheckConstraint,
    Index, text
)
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Hall(Base):
    __tablename__ = "hall"

    hallid = Column(Integer, primary_key=True)
    hallname = Column(String(50), nullable=False)
    totalseats = Column(Integer, nullable=False)

    __table_args__ = (
        CheckConstraint("totalseats > 0"),
    )


class Seat(Base):
    __tablename__ = "seat"

    seatid = Column(Integer, primary_key=True)
    hallid = Column(Integer, ForeignKey("hall.hallid"), nullable=False)
    rownumber = Column(Integer, nullable=False)
    seatnumber = Column(Integer, nullable=False)
    seattype = Column(String(50), nullable=False, server_default="Standard")

    __table_args__ = (
        CheckConstraint("rownumber > 0"),
        CheckConstraint("seatnumber > 0"),
        UniqueConstraint("hallid", "rownumber", "seatnumber"),
    )


class Client(Base):
    __tablename__ = "client"

    clientid = Column(Integer, primary_key=True)
    fullname = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    phone = Column(String(20), unique=True, nullable=False)


class Movie(Base):
    __tablename__ = "movie"

    movieid = Column(Integer, primary_key=True)
    title = Column(String(150), nullable=False)
    releaseyear = Column(Integer)
    baseprice = Column(Numeric(8, 2), nullable=False)

    __table_args__ = (
        CheckConstraint("releaseyear > 1900"),
        CheckConstraint("baseprice >= 0"),
    )


class Genre(Base):
    __tablename__ = "genre"

    genreid = Column(Integer, primary_key=True)
    genrename = Column(String(100), unique=True, nullable=False)


class MovieGenre(Base):
    __tablename__ = "movie_genre"

    movieid = Column(Integer, ForeignKey("movie.movieid"), primary_key=True)
    genreid = Column(Integer, ForeignKey("genre.genreid"), primary_key=True)


class Screening(Base):
    __tablename__ = "screening"

    screeningid = Column(Integer, primary_key=True)
    movieid = Column(Integer, ForeignKey("movie.movieid"), nullable=False)
    hallid = Column(Integer, ForeignKey("hall.hallid"), nullable=False)
    showtime = Column(DateTime, nullable=False)

    __table_args__ = (
        UniqueConstraint("hallid", "showtime"),
        Index("idx_screening_movie", "movieid", "showtime"),
    )


class Order(Base):
    __tablename__ = "ORDER"

    orderid = Column(Integer, primary_key=True)
    clientid = Column(Integer, ForeignKey("client.clientid"), nullable=False)
    orderdate = Column(DateTime, nullable=False, server_default=text("current_timestamp"))
    status = Column(String(20), nullable=False, server_default="pending")

    __table_args__ = (
        CheckConstraint("status in ('pending', 'paid', 'cancelled')"),
        Index("idx_order_client", "clientid"),
    )


class Ticket(Base):
    __tablename__ = "ticket"

    ticketid = Column(Integer, primary_key=True)
    orderid = Column(Integer, ForeignKey("ORDER.orderid", ondelete="CASCADE"), nullable=False)
    seatid = Column(Integer, ForeignKey("seat.seatid"), nullable=False)
    screeningid = Column(Integer, ForeignKey("screening.screeningid"), nullable=False)
    price = Column(Numeric(8, 2), nullable=False)

    __table_args__ = (
        UniqueConstraint("seatid", "screeningid"),
        CheckConstraint("price >= 0"),
        Index("idx_ticket_order", "orderid"),
    )


class Payment(Base):
    __tablename__ = "payment"

    paymentid = Column(Integer, primary_key=True)
    orderid = Column(Integer, ForeignKey("ORDER.orderid"), nullable=False)
    amount = Column(Numeric(10, 2), nullable=False)
    paymentdate = Column(DateTime, nullable=False, server_default=text("current_timestamp"))
    paymentmethod = Column(String(50), nullable=False)

    __table_args__ = (
        CheckConstraint("amount > 0"),
    )
