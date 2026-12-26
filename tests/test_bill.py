import unittest
from decimal import Decimal

from restaurant.bill import split_equally
from restaurant.menu import Dish
from restaurant.order import Order


class BillTest(unittest.TestCase):
    def setUp(self):
        self.order = Order(table=5)
        self.order.add(Dish("Вечеря", Decimal("790")))

    def test_parts_equal_total(self):
        parts = split_equally(self.order, 3)
        self.assertEqual(sum(parts), self.order.total)
        self.assertEqual(parts, [Decimal("263.34"), Decimal("263.33"), Decimal("263.33")])

    def test_rejects_zero_guests(self):
        with self.assertRaises(ValueError):
            split_equally(self.order, 0)
