"""Демонстрація роботи ядра системи."""
from decimal import Decimal

from restaurant.bill import split_equally
from restaurant.menu import Dish, Menu
from restaurant.order import Order


def demo_order() -> Order:
    menu = Menu()
    menu.add(Dish("Котлета по-київськи", Decimal("245")))
    menu.add(Dish("Вареники з картоплею", Decimal("165")))
    menu.add(Dish("Узвар", Decimal("45")))

    order = Order(table=5)
    order.add(menu.get("Котлета по-київськи"), 2, "без цибулі")
    order.add(menu.get("Вареники з картоплею"))
    order.add(menu.get("Узвар"), 3)
    return order


if __name__ == "__main__":
    order = demo_order()
    print(f"Стіл {order.table}")
    for item in order.items:
        print(f"  {item.dish.name} x {item.quantity} = {item.total} грн")
    print(f"Разом: {order.total} грн")
    parts = ", ".join(str(part) for part in split_equally(order, 3))
    print(f"На трьох гостей: {parts} грн")
