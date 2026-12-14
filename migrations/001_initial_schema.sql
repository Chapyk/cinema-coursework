
create table hall (
    hallid serial primary key,
    hallname varchar(50) not null,
    totalseats integer not null check (totalseats > 0)
);

create table seat (
    seatid serial primary key,
    hallid integer not null references hall(hallid),
    rownumber integer not null check (rownumber > 0),
    seatnumber integer not null check (seatnumber > 0),
    seattype varchar(50) not null default 'Standard'
);

create table client (
    clientid serial primary key,
    fullname varchar(100) not null,
    email varchar(100) unique not null,
    phone varchar(20) unique not null
);

create table movie (
    movieid serial primary key,
    title varchar(150) not null,
    releaseyear integer check (releaseyear > 1900),
    baseprice numeric(8,2) not null check (baseprice >= 0)
);

create table genre (
    genreid serial primary key,
    genrename varchar(100) unique not null
);

create table movie_genre (
    movieid integer not null references movie(movieid),
    genreid integer not null references genre(genreid),
    primary key (movieid, genreid)
);

create table screening (
    screeningid serial primary key,
    movieid integer not null references movie(movieid),
    hallid integer not null references hall(hallid),
    showtime timestamp not null,
    unique (hallid, showtime)
);

create table "ORDER" (
    orderid serial primary key,
    clientid integer not null references client(clientid),
    orderdate timestamp not null default current_timestamp
);

create table ticket (
    ticketid serial primary key,
    orderid integer not null references "ORDER"(orderid),
    seatid integer not null references seat(seatid),
    screeningid integer not null references screening(screeningid),
    unique (seatid, screeningid)
);

create table payment (
    paymentid serial primary key,
    orderid integer not null references "ORDER"(orderid),
    amount numeric(10,2) not null check (amount > 0),
    paymentdate timestamp not null default current_timestamp,
    paymentmethod varchar(50) not null
);
