import unittest

from pricing import final_price


class TestFinalPrice(unittest.TestCase):
    def test_regular_user_pays_full_price(self):
        self.assertEqual(final_price(100, False), 100)

    def test_member_gets_10_percent_off(self):
        self.assertEqual(final_price(100, True), 90)

    def test_member_discount_keeps_decimal(self):
        self.assertEqual(final_price(15, True), 13.5)


if __name__ == "__main__":
    unittest.main()
