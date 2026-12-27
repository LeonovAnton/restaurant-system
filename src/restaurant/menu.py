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


class DishUnavailableError(Exception):
    """Страва перебуває у стоп-листі."""


class Menu:
    def __init__(self):
        self._dishes = {}
        self._stop_list = set()

    def add(self, dish: Dish) -> None:
        self._dishes[dish.name] = dish

    def get(self, name: str) -> Dish:
        if name not in self._dishes:
            raise KeyError(f"Страви «{name}» немає в меню")
        if name in self._stop_list:
            raise DishUnavailableError(f"Страва «{name}» у стоп-листі")
        return self._dishes[name]

    def stop(self, name: str) -> None:
        """Додає страву до стоп-листа."""
        if name not in self._dishes:
            raise KeyError(f"Страви «{name}» немає в меню")
        self._stop_list.add(name)

    def resume(self, name: str) -> None:
        """Прибирає страву зі стоп-листа."""
        self._stop_list.discard(name)
