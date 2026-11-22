import unittest

from src.rectangle import area
from src.rectangle import perimeter


class RectangleTestCase(unittest.TestCase):
    def test_zero_mul(self):
        res = area(10, 0)
        self.assertEqual(res, 0)

    def test_square_mul(self):
        res = area(10, 10)
        self.assertEqual(res, 100)

    def test_positive_area(self):
        res = area(3, 4)
        self.assertEqual(res, 12)

    def test_positive_perimeter(self):
        res = perimeter(3, 4)
        self.assertEqual(res, 14)

    def test_zero_perimeter(self):
        res = perimeter(0, 0)
        self.assertEqual(res, 0)

    def test_big_values_area(self):
        res = area(10**20, 10**20)
        self.assertEqual(res, 10**40)

    def test_big_values_perimeter(self):
        res = perimeter(10**20, 10**20)
        self.assertEqual(res, 4 * 10**20)
