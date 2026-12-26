"""Рахунок гостя."""
from decimal import Decimal

from .order import Order


def split_equally(order: Order, guests: int) -> list:
    """Ділить суму порівну. Залишок копійок додається першим гостям."""
    if guests < 1:
        raise ValueError("Кількість гостей повинна бути не меншою за 1")
    kopecks = int(order.total * 100)
    share, rest = divmod(kopecks, guests)
    return [Decimal(share + (1 if i < rest else 0)) / 100 for i in range(guests)]
