import unittest
from decimal import Decimal

from restaurant.menu import Dish, Menu
from restaurant.order import Order


class OrderTest(unittest.TestCase):
    def setUp(self):
        self.menu = Menu()
        self.menu.add(Dish("Борщ", Decimal("135")))

    def test_total(self):
        order = Order(table=1)
        order.add(self.menu.get("Борщ"), 2)
        self.assertEqual(order.total, Decimal("270"))

    def test_rejects_zero_quantity(self):
        with self.assertRaises(ValueError):
            Order(table=1).add(self.menu.get("Борщ"), 0)

    def test_rejects_non_positive_price(self):
        with self.assertRaises(ValueError):
            Dish("Борщ", Decimal("0"))

    def test_unknown_dish(self):
        with self.assertRaises(KeyError):
            self.menu.get("Піца")
