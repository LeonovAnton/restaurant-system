"""Програма лояльності."""
from decimal import Decimal


def apply_bonus(total: Decimal, balance: Decimal, amount: Decimal) -> Decimal:
    """Повертає суму до сплати після списання бонусів (1 бонус = 1 грн)."""
    if amount < 0:
        raise ValueError("Кількість бонусів не може бути від'ємною")
    if amount > balance:
        raise ValueError("На рахунку гостя недостатньо бонусів")
    if amount > total:
        raise ValueError("Бонусів не може бути більше за суму рахунку")
    return total - amount
