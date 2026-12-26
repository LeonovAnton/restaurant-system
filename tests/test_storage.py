import unittest
from decimal import Decimal

from restaurant.menu import Dish
from restaurant.order import Order
from restaurant.storage import OrderStorage


class StorageTest(unittest.TestCase):
    def setUp(self):
        self.storage = OrderStorage(":memory:")
        self.addCleanup(self.storage.close)

    def test_saved_order_can_be_loaded(self):
        order = Order(table=5)
        order.add(Dish("Узвар", Decimal("45")), 3, "без цукру")
        loaded = self.storage.load(self.storage.save(order))
        self.assertEqual(loaded, order)

    def test_missing_order(self):
        with self.assertRaises(KeyError):
            self.storage.load(99)
