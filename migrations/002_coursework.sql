
alter table "ORDER"
add column status varchar(20) not null default 'pending'
check (status in ('pending', 'paid', 'cancelled'));


alter table ticket
add column price numeric(8,2) not null
check (price >= 0);


alter table seat
add unique (hallid, rownumber, seatnumber);


alter table ticket
drop constraint ticket_orderid_fkey;

alter table ticket
add foreign key (orderid)
references "ORDER"(orderid) on delete cascade;


create index idx_order_client
on "ORDER"(clientid);

create index idx_ticket_order
on ticket(orderid);

create index idx_screening_movie
on screening(movieid, showtime);
