import unittest
from decimal import Decimal

from restaurant.menu import Dish, DishUnavailableError, Menu


class StopListTest(unittest.TestCase):
    def setUp(self):
        self.menu = Menu()
        self.menu.add(Dish("Дорадо", Decimal("380")))

    def test_stopped_dish_cannot_be_ordered(self):
        self.menu.stop("Дорадо")
        with self.assertRaises(DishUnavailableError):
            self.menu.get("Дорадо")

    def test_dish_is_available_after_resume(self):
        self.menu.stop("Дорадо")
        self.menu.resume("Дорадо")
        self.assertEqual(self.menu.get("Дорадо").price, Decimal("380"))

    def test_unknown_dish_cannot_be_stopped(self):
        with self.assertRaises(KeyError):
            self.menu.stop("Піца")
