"""Меню ресторану."""
from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Dish:
    name: str
    price: Decimal

    def __post_init__(self):
        if not self.name.strip():
            raise ValueError("Вкажіть назву страви")
        if self.price <= 0:
            raise ValueError("Ціна повинна бути більшою за нуль")


class Menu:
    def __init__(self):
        self._dishes = {}

    def add(self, dish: Dish) -> None:
        self._dishes[dish.name] = dish

    def get(self, name: str) -> Dish:
        if name not in self._dishes:
            raise KeyError(f"Страви «{name}» немає в меню")
        return self._dishes[name]
