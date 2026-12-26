"""Tests for the BMI Calculator. Run with: python -m unittest -v"""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import main


def run_program(answers):
    """Run the program with typed answers and return everything it printed."""
    output = io.StringIO()
    with patch("builtins.input", side_effect=answers), redirect_stdout(output):
        main.main()
    return output.getvalue()


class TestCalculateBmi(unittest.TestCase):
    def test_uses_weight_divided_by_height_squared(self):
        self.assertEqual(main.calculate_bmi(80, 2), 20)

    def test_rounds_to_two_decimal_places(self):
        self.assertEqual(main.calculate_bmi(70, 1.75), 22.86)


class TestGetCategory(unittest.TestCase):
    def test_category_boundaries(self):
        cases = [
            (18.49, "Underweight"),
            (18.5, "Normal"),
            (24.9, "Normal"),
            (24.99, "Normal"),
            (25, "Overweight"),
            (29.9, "Overweight"),
            (29.99, "Overweight"),
            (30, "Obese"),
        ]
        for bmi, expected in cases:
            with self.subTest(bmi=bmi):
                self.assertEqual(main.get_category(bmi), expected)


class TestProgram(unittest.TestCase):
    def test_shows_bmi_and_category(self):
        output = run_program(["70", "1.75", "no"])
        self.assertIn("Your BMI is: 22.86", output)
        self.assertIn("Category: Normal", output)

    def test_always_shows_two_decimal_places(self):
        self.assertIn("Your BMI is: 20.00", run_program(["80", "2", "no"]))

    def test_non_numeric_input_is_rejected(self):
        for bad in ["abc", "", "70kg", "nan", "inf"]:
            with self.subTest(value=bad):
                output = run_program([bad, "70", bad, "1.75", "no"])
                self.assertEqual(output.count("Please enter a number"), 2)
                self.assertIn("Your BMI is: 22.86", output)

    def test_zero_and_negative_input_is_rejected(self):
        for bad in ["0", "-5"]:
            with self.subTest(value=bad):
                output = run_program([bad, "70", bad, "1.75", "no"])
                self.assertEqual(output.count("must be greater than zero"), 2)
                self.assertIn("Your BMI is: 22.86", output)

    def test_can_calculate_again(self):
        output = run_program(["70", "1.75", "yes", "95", "1.7", "no"])
        self.assertIn("Your BMI is: 22.86", output)
        self.assertIn("Your BMI is: 32.87", output)
        self.assertIn("Goodbye", output)

    def test_invalid_yes_no_answer_is_asked_again(self):
        output = run_program(["70", "1.75", "maybe", "N"])
        self.assertIn("Please enter yes or no", output)
        self.assertIn("Goodbye", output)


if __name__ == "__main__":
    unittest.main()
