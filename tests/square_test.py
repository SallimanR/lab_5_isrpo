import unittest

from src.square import area
from src.square import perimeter


class SquareTestCase(unittest.TestCase):
    def test_zero_side_area(self):
        res = area(0)
        self.assertEqual(res, 0)

    def test_positive_side_area(self):
        res = area(5)
        self.assertEqual(res, 25)

    def test_positive_side_perimeter(self):
        res = perimeter(7)
        self.assertEqual(res, 28)

    def test_zero_side_perimeter(self):
        res = perimeter(0)
        self.assertEqual(res, 0)

    def test_big_values_area(self):
        res = area(10**20)
        self.assertEqual(res, 10**40)

    def test_big_values_perimeter(self):
        res = perimeter(10**20)
        self.assertEqual(res, 4 * 10**20)
