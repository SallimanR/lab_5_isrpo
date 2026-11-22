import math
import unittest

from src.circle import area
from src.circle import perimeter


class CircleTestCase(unittest.TestCase):
    def test_zero_radius_area(self):
        res = area(0)
        self.assertEqual(res, 0)

    def test_positive_radius_area(self):
        res = area(2)
        self.assertAlmostEqual(res, 12.566370614359172)

    def test_positive_radius_perimeter(self):
        res = perimeter(3)
        self.assertAlmostEqual(res, 18.84955592153876)

    def test_zero_radius_perimeter(self):
        res = perimeter(0)
        self.assertEqual(res, 0)

    def test_big_values_area(self):
        res = area(10**20)
        self.assertAlmostEqual(res, math.pi * 10**40)

    def test_big_values_perimeter(self):
        res = perimeter(10**20)
        self.assertAlmostEqual(res, 2 * math.pi * 10**20)
