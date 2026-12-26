"""Замовлення за столом."""
from dataclasses import dataclass, field
from decimal import Decimal

from .menu import Dish


@dataclass
class OrderItem:
    dish: Dish
    quantity: int
    comment: str = ""

    @property
    def total(self) -> Decimal:
        return self.dish.price * self.quantity


@dataclass
class Order:
    table: int
    items: list = field(default_factory=list)

    def add(self, dish: Dish, quantity: int = 1, comment: str = "") -> None:
        if quantity < 1:
            raise ValueError("Кількість повинна бути не меншою за 1")
        self.items.append(OrderItem(dish, quantity, comment))

    @property
    def total(self) -> Decimal:
        return sum((item.total for item in self.items), Decimal("0"))
