import unittest

from restaurant import kitchen


class KitchenTest(unittest.TestCase):
    def test_delay_starts_after_limit(self):
        self.assertFalse(kitchen.is_delayed(kitchen.DELAY_LIMIT_MIN))
        self.assertTrue(kitchen.is_delayed(kitchen.DELAY_LIMIT_MIN + 1))
