
import unittest
from pkg.calculator import Calculator

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_addition(self):
        result = self.calculator.evaluate("3 + 5")
        self.assertEqual(result, 8)

    def test_subtraction(self):
        result = self.calculator.evaluate("10 - 4")
        self.assertEqual(result, 6)

    def test_multiplication(self):
        result = self.calculator.evaluate("6 * 7")
        self.assertEqual(result, 42)

    def test_division(self):
        result = self.calculator.evaluate("20 / 5")
        self.assertEqual(result, 4)

    def test_precedence(self):
        result = self.calculator.evaluate("3 + 7 * 2")
        self.assertEqual(result, 17)

    def test_nested_expression(self):
        result = self.calculator.evaluate("2 * (3 + 5)")
        self.assertEqual(result, 16)

    def test_complex_expression(self):
        result = self.calculator.evaluate("10 + 2 * 6 - 4 / 2")
        self.assertEqual(result, 20)

    def test_empty_expression(self):
        result = self.calculator.evaluate("")
        self.assertIsNone(result)

    def test_whitespace_expression(self):
        result = self.calculator.evaluate("   ")
        self.assertIsNone(result)

if __name__ == "__main__":
    unittest.main()
