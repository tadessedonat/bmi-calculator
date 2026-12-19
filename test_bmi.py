import unittest
from bmi import calculate_bmi, get_bmi_category


class TestBMI(unittest.TestCase):

    def test_bmi_calculation(self):
        self.assertAlmostEqual(calculate_bmi(70, 1.75), 22.86, places=2)

    def test_underweight(self):
        self.assertEqual(get_bmi_category(17), "Underweight")

    def test_normal_weight(self):
        self.assertEqual(get_bmi_category(22), "Normal weight")

    def test_overweight(self):
        self.assertEqual(get_bmi_category(27), "Overweight")

    def test_obesity(self):
        self.assertEqual(get_bmi_category(32), "Obesity")

    def test_invalid_weight(self):
        with self.assertRaises(ValueError):
            calculate_bmi(0, 1.75)

    def test_invalid_height(self):
        with self.assertRaises(ValueError):
            calculate_bmi(70, 0)


if __name__ == "__main__":
    unittest.main()