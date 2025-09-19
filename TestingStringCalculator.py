import unittest
from Calculator import StringCalculator

class TestStringCalculator(unittest.TestCase):
    def test_empty_string_returns_zero(self):
        sc = StringCalculator()
        self.assertEqual(sc.add(""), 0)

    def test_single_number_returns_itself(self):  # ? Step 2 test
        sc = StringCalculator()
        self.assertEqual(sc.add("5"), 5)

    def test_two_numbers_return_sum(self):  # ? Step 3 test
        sc = StringCalculator()
        self.assertEqual(sc.add("1,2"), 3)

    def test_multiple_numbers_return_sum(self):  # ? Step 4 test
        sc = StringCalculator()
        self.assertEqual(sc.add("1,2,3,4,5"), 15)

    def test_multiple_numbers_newline_seprated_return_sum(self):
        sc = StringCalculator()
        self.assertEqual(sc.add("1\n4\n5\n2"),12)

    def test_mix_of_comma_and_newline(self):
        calc = StringCalculator()
        self.assertEqual(calc.add("3,\n6\n5,7"), 21) 

    def test_custom_single_char_delimiter(self):
        sc = StringCalculator()
        self.assertEqual(sc.add("//;\n1;2;3"), 6)

    def test_negative_number_should_raise_exception(self):
        sc = StringCalculator()
        with self.assertRaises(ValueError) as context:
            sc.add("1,-2,3")
        self.assertIn("negatives not allowed", str(context.exception))
        self.assertIn("-2", str(context.exception))

if __name__ == "__main__":
    unittest.main()
