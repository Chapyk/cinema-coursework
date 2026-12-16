
# Опис SQL-запитів

У проєкті реалізовано шість основних сценаріїв
роботи з базою даних.

Запити виконуються через SQLAlchemy ORM.
Нижче наведено їхні SQL-еквіваленти.
Параметри з двокрапкою передаються застосунком.
Перевірки та керування транзакціями виконуються
в коді Python.

## 1. Створення замовлення (INSERT)

Бізнес-питання: як клієнту забронювати декілька
місць на обраний сеанс?

Функції: book_tickets(), create_order().

Перед створенням замовлення перевіряються:

- існування клієнта та сеансу;
- коректність ідентифікаторів;
- відсутність повторюваних місць;
- відповідність місць залу сеансу;
- доступність місць для бронювання.

Основні SQL-операції:

```sql
begin;

select * from client
where clientid = :clientid;

select * from screening
where screeningid = :screeningid;

select * from movie
where movieid = :movieid;

insert into "ORDER" (clientid, status)
values (:clientid, 'pending')
returning orderid, orderdate;

select * from seat
where seatid = :seatid;

select ticketid from ticket
where seatid = :seatid
and screeningid = :screeningid;

insert into ticket (orderid, seatid, screeningid, price)
values (:orderid, :seatid, :screeningid, :price)
returning ticketid;

commit;
```

Перевірка місця та створення квитка виконуються
для кожного обраного місця.

Усі операції виконуються в одній транзакції.
Якщо хоча б одне місце зайняте або некоректне,
виконується ROLLBACK.

Обмеження UNIQUE (seatid, screeningid) додатково
захищає від подвійного бронювання.

Приклад виклику:

```python
book_tickets(1, 4, [5, 6])
```

Результат на початкових даних:

| Параметр | Значення |
|---|---|
| orderid | 4 |
| clientid | 1 |
| status | pending |
| Фільм | Залаштунки |
| Місця | 5, 6 |
| Кількість квитків | 2 |
| Загальна вартість | 500.00 |

## 2. Оновлення замовлення (UPDATE)

Бізнес-питання: як оплатити або скасувати
наявне замовлення?

Функції: change_order_status(), update_order_status().

Дозволені переходи статусів:

- pending → paid;
- pending → cancelled.

Повторна оплата або скасування завершеного
замовлення заборонені.

На початку транзакції виконується блокування:

```sql
select * from "ORDER"
where orderid = :orderid
for update;
```

Після перевірки статусу отримуються квитки:

```sql
select * from ticket
where orderid = :orderid;
```

При оплаті застосунок розраховує загальну
вартість квитків та створює платіж.

```sql
insert into payment (orderid, amount, paymentmethod)
values (:orderid, :amount, :paymentmethod);

update "ORDER"
set status = 'paid'
where orderid = :orderid;
```

При скасуванні квитки видаляються,
а заброньовані місця звільняються.

```sql
delete from ticket
where orderid = :orderid;

update "ORDER"
set status = 'cancelled'
where orderid = :orderid;
```

Усі зміни виконуються в одній транзакції.

SELECT FOR UPDATE забезпечує песимістичне
блокування замовлення до завершення транзакції.

Приклад виклику:

```python
change_order_status(4, "cancelled")
```

Результат:

```text
{'orderid': 4, 'status': 'cancelled'}
```

## 3. Видалення замовлення (DELETE)

Бізнес-питання: як видалити непотрібне
скасоване замовлення?

Функції: remove_order(), delete_order().

Видаляти можна лише замовлення зі статусом
cancelled, які не мають пов'язаних платежів.

```sql
begin;

select * from "ORDER"
where orderid = :orderid
for update;

select paymentid from payment
where orderid = :orderid
limit 1;

-- Після перевірки статусу та відсутності платежів

delete from "ORDER"
where orderid = :orderid;

commit;
```

Використовується фізичне видалення (Hard Delete).

Для пов'язаних квитків у базі даних передбачено
ON DELETE CASCADE.

Приклад виклику:

```python
remove_order(4)
```

Результат:

```text
{'orderid': 4, 'deleted': True}
```

## 4. Пошук фільмів (SELECT)

Бізнес-питання: як знайти фільми за назвою
та переглянути їхні ціни?

Функції: find_movies(), search_movies().

```sql
select movieid, title, releaseyear, baseprice
from movie
where title ilike :pattern
order by baseprice, movieid
limit :limit
offset :offset;
```

ILIKE виконує пошук без урахування регістру.
Параметр pattern формується з назви фільму
та символів %.

ORDER BY сортує фільми за ціною.
LIMIT та OFFSET забезпечують пагінацію.

Приклад виклику:

```python
find_movies("", 2, 0)
```

Результат:

| movieid | title | releaseyear | baseprice |
|---|---|---|---|
| 3 | Потяг "Червона рута" | 2026 | 180.00 |
| 2 | Бійцівський клуб | 1999 | 200.00 |

## 5. Перегляд сеансів (SELECT)

Бізнес-питання: які сеанси доступні
для обраного фільму в базі даних?

Функції: list_screenings(), get_screenings().

```sql
select
    sc.screeningid,
    m.title,
    sc.hallid,
    sc.showtime
from screening sc
join movie m on sc.movieid = m.movieid
where sc.movieid = :movieid
order by sc.showtime, sc.screeningid
limit :limit
offset :offset;
```

JOIN дозволяє отримати назву фільму
з пов'язаної таблиці MOVIE.

Результати сортуються за датою та часом сеансу.
Фільтрація за поточною датою не використовується.

Приклад виклику:

```python
list_screenings(1)
```

Приклад результату:

| screeningid | movie | hallid | showtime |
|---|---|---|---|
| 1 | Залаштунки | 1 | 2026-12-17 18:00 |
| 4 | Залаштунки | 1 | 2026-12-19 17:30 |

Дати сеансів залежать від дати заповнення бази
початковими даними.

## 6. Аналітичний звіт про продажі

Бізнес-питання: які фільми приносять
кінотеатру найбільше доходу?

Функції: sales_report(), get_sales_report().

```sql
select
    m.movieid,
    m.title,
    count(t.ticketid) as tickets_sold,
    sum(t.price) as revenue
from movie m
join screening sc on m.movieid = sc.movieid
join ticket t on sc.screeningid = t.screeningid
join "ORDER" o on t.orderid = o.orderid
where o.status = 'paid'
group by m.movieid, m.title
having sum(t.price) >= :min_revenue
order by revenue desc, m.movieid;
```

Запит об'єднує чотири таблиці:

- MOVIE;
- SCREENING;
- TICKET;
- ORDER.

COUNT підраховує кількість проданих квитків.

SUM розраховує загальну вартість квитків
для кожного фільму.

WHERE відбирає лише оплачені замовлення.

GROUP BY групує результати за фільмами.

HAVING дозволяє відфільтрувати фільми
за мінімальним доходом.

Для розрахунку доходу використовується фактична
ціна квитка, а не поточна базова ціна фільму.

Приклад виклику:

```python
sales_report()
```

Результат на початкових даних:

| Фільм | Продано квитків | Дохід, грн |
|---|---:|---:|
| Залаштунки | 3 | 750.00 |
| Бійцівський клуб | 1 | 200.00 |

Загальний дохід: 950.00 грн.

Приклад фільтрації:

```python
sales_report(500)
```

Результат:

| Фільм | Продано квитків | Дохід, грн |
|---|---:|---:|
| Залаштунки | 3 | 750.00 |

Звіт не включає фільми, на які ще не було
продано жодного квитка.

## Перевірка запитів

Усі сценарії перевіряються інтеграційними тестами
в окремій базі даних.

Додатково перевіряються:

- відкат транзакції при помилці;
- некоректні вхідні дані;
- повторна оплата;
- заборона видалення оплачених замовлень;
- каскадне видалення;
- звільнення місць після скасування;
- пагінація;
- правильність аналітичних результатів.

Для демонстрації всіх шести сценаріїв:

```bash
docker compose run --rm app python -m scripts.demo
```

Команда виконується після міграцій та заповнення
бази початковими даними.
