
begin;

insert into hall (hallname, totalseats) values
('Зал 1 (2D)', 100),
('Зал 2 (3D)', 60),
('Зал 3 (VIP)', 30);

insert into seat (hallid, rownumber, seatnumber, seattype) values
(1, 1, 5, 'Standard'),
(1, 1, 6, 'Standard'),
(2, 3, 10, 'Comfort'),
(3, 2, 2, 'VIP'),
(1, 1, 7, 'Standard'),
(1, 1, 8, 'Standard');

insert into client (fullname, email, phone) values
('Йосип Бігуді', 'yosip@example.com', '+380691122333'),
('Марія Потужна', 'maria@example.com', '+380672223344'),
('Іван Переможний', 'ivan@example.com', '+380523334455');

insert into movie (title, releaseyear, baseprice) values
('Залаштунки', 2026, 250.00),
('Бійцівський клуб', 1999, 200.00),
('Потяг "Червона рута"', 2026, 180.00),
('Матриця', 1999, 220.00);

insert into genre (genrename) values
('психологічний хоррор'),
('психологічний трилер'),
('комедія'),
('фантастика');

insert into movie_genre (movieid, genreid) values
(1, 1),
(2, 2),
(3, 3),
(4, 4);

insert into screening (movieid, hallid, showtime) values
(1, 1, current_date + interval '1 day 18 hours'),
(2, 2, current_date + interval '2 days 20 hours 30 minutes'),
(3, 3, current_date + interval '3 days 15 hours'),
(1, 1, current_date + interval '3 days 17 hours 30 minutes');

insert into "ORDER" (clientid, status) values
(1, 'paid'),
(2, 'paid'),
(3, 'pending');

insert into ticket (orderid, seatid, screeningid, price) values
(1, 1, 1, 250.00),
(1, 2, 1, 250.00),
(2, 3, 2, 200.00),
(3, 4, 3, 180.00),
(2, 2, 4, 250.00);

insert into payment (orderid, amount, paymentmethod) values
(1, 500.00, 'Credit Card'),
(2, 450.00, 'Apple Pay');

commit;
