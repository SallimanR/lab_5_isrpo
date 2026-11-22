import unittest

from src.triangle import area
from src.triangle import perimeter


class TriangleTestCase(unittest.TestCase):
    def test_zero_base_area(self):
        res = area(0, 10)
        self.assertEqual(res, 0)

    def test_zero_height_area(self):
        res = area(10, 0)
        self.assertEqual(res, 0)

    def test_positive_area(self):
        res = area(10, 4)
        self.assertEqual(res, 20)

    def test_positive_perimeter(self):
        res = perimeter(3, 4, 5)
        self.assertEqual(res, 12)

    def test_zero_sides_perimeter(self):
        res = perimeter(0, 0, 0)
        self.assertEqual(res, 0)

    def test_big_values_area(self):
        res = area(10**20, 10**20)
        self.assertEqual(res, 5e39)

    def test_big_values_perimeter(self):
        res = perimeter(10**20, 10**20, 10**20)
        self.assertEqual(res, 3 * 10**20)
