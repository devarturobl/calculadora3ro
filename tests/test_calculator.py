import unittest

from calculator import calculate


class CalculatorTests(unittest.TestCase):
    def test_calculates_basic_arithmetic_with_precedence(self):
        self.assertEqual(calculate("2 + 3 * 4"), "14")

    def test_calculates_parenthesized_expression(self):
        self.assertEqual(calculate("(2 + 3) * 4"), "20")

    def test_reports_division_by_zero(self):
        self.assertEqual(calculate("8 / 0"), "Error")


if __name__ == "__main__":
    unittest.main()
