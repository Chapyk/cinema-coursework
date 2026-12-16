
from pprint import pprint

from src.services import (
    book_tickets,
    change_order_status,
    remove_order,
    find_movies,
    list_screenings,
    sales_report
)


def main():

    print("\n1. Створення замовлення (INSERT)")
    order = book_tickets(1, 4, [5, 6])
    pprint(order)

    orderid = order["orderid"]

    print("\n2. Скасування замовлення (UPDATE)")
    pprint(change_order_status(orderid, "cancelled"))

    print("\n3. Видалення замовлення (DELETE)")
    pprint(remove_order(orderid))

    print("\n4. Пошук фільмів (SELECT)")
    pprint(find_movies("", 2, 0))

    print("\n5. Перегляд сеансів (SELECT)")
    pprint(list_screenings(1))

    print("\n6. Звіт про продажі (аналітичний SELECT)")
    pprint(sales_report())

    print("\nДемонстрацію завершено")


if __name__ == "__main__":
    main()
