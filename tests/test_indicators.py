"""Tests for stock_market_signals.indicators."""

import unittest

from stock_market_signals import simple_moving_average


class TestSimpleMovingAverage(unittest.TestCase):
    """Unit tests for simple_moving_average."""

    # ------------------------------------------------------------------
    # Basic correctness
    # ------------------------------------------------------------------

    def test_basic_period_3(self):
        prices = [1, 2, 3, 4, 5]
        result = simple_moving_average(prices, period=3)
        self.assertEqual(result, [None, None, 2.0, 3.0, 4.0])

    def test_period_1_returns_each_price(self):
        prices = [10, 20, 30]
        result = simple_moving_average(prices, period=1)
        self.assertEqual(result, [10.0, 20.0, 30.0])

    def test_period_equals_length(self):
        prices = [2, 4, 6]
        result = simple_moving_average(prices, period=3)
        self.assertEqual(result, [None, None, 4.0])

    def test_period_greater_than_length(self):
        prices = [1, 2]
        result = simple_moving_average(prices, period=5)
        self.assertEqual(result, [None, None])

    def test_single_price_period_1(self):
        result = simple_moving_average([42], period=1)
        self.assertEqual(result, [42.0])

    def test_float_prices(self):
        prices = [1.5, 2.5, 3.5]
        result = simple_moving_average(prices, period=2)
        self.assertEqual(result, [None, 2.0, 3.0])

    def test_mixed_int_float_prices(self):
        prices = [1, 2.0, 3, 4.0]
        result = simple_moving_average(prices, period=2)
        self.assertEqual(result, [None, 1.5, 2.5, 3.5])

    def test_result_length_matches_input_length(self):
        prices = list(range(10))
        result = simple_moving_average(prices, period=3)
        self.assertEqual(len(result), len(prices))

    def test_none_count_equals_period_minus_one(self):
        prices = list(range(10))
        period = 4
        result = simple_moving_average(prices, period=period)
        none_count = sum(1 for v in result if v is None)
        self.assertEqual(none_count, period - 1)

    def test_known_stock_like_values(self):
        # 5-day SMA for a short price series
        prices = [10, 11, 12, 13, 14, 15, 16]
        result = simple_moving_average(prices, period=5)
        expected = [None, None, None, None, 12.0, 13.0, 14.0]
        self.assertEqual(result, expected)

    # ------------------------------------------------------------------
    # Input validation / error handling
    # ------------------------------------------------------------------

    def test_empty_prices_raises_value_error(self):
        with self.assertRaises(ValueError):
            simple_moving_average([], period=3)

    def test_period_zero_raises_value_error(self):
        with self.assertRaises(ValueError):
            simple_moving_average([1, 2, 3], period=0)

    def test_negative_period_raises_value_error(self):
        with self.assertRaises(ValueError):
            simple_moving_average([1, 2, 3], period=-1)

    def test_non_numeric_price_raises_type_error(self):
        with self.assertRaises(TypeError):
            simple_moving_average([1, "two", 3], period=2)


if __name__ == "__main__":
    unittest.main()
