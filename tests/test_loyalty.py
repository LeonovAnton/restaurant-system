import unittest
from decimal import Decimal

from restaurant.bill import split_equally
from restaurant.loyalty import apply_bonus
from restaurant.menu import Dish, Menu
from restaurant.order import Order
from restaurant.storage import OrderStorage


class LoyaltyTest(unittest.TestCase):
    def test_bonus_reduces_total(self):
        self.assertEqual(
            apply_bonus(Decimal("790"), Decimal("200"), Decimal("120")),
            Decimal("670"),
        )

    def test_whole_balance_can_be_used(self):
        self.assertEqual(
            apply_bonus(Decimal("790"), Decimal("120"), Decimal("120")),
            Decimal("670"),
        )

    def test_rejects_more_than_balance(self):
        with self.assertRaises(ValueError):
            apply_bonus(Decimal("790"), Decimal("120"), Decimal("120.01"))

    def test_rejects_more_than_total(self):
        with self.assertRaises(ValueError):
            apply_bonus(Decimal("100"), Decimal("200"), Decimal("150"))


class OrderFlowTest(unittest.TestCase):
    """Інтеграційний тест: меню, замовлення, сховище, рахунок."""

    def test_order_is_saved_and_split(self):
        menu = Menu()
        menu.add(Dish("Вареники", Decimal("165")))
        menu.add(Dish("Узвар", Decimal("45")))
        order = Order(table=5)
        order.add(menu.get("Вареники"), 2)
        order.add(menu.get("Узвар"), 2)

        storage = OrderStorage(":memory:")
        self.addCleanup(storage.close)
        loaded = storage.load(storage.save(order))

        self.assertEqual(loaded.total, Decimal("420"))
        self.assertEqual(split_equally(loaded, 2), [Decimal("210"), Decimal("210")])
