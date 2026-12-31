import math
import unittest

from robot_geometry_toolkit import (
    degrees_to_radians,
    radians_to_degrees,
    normalize_angle,
    heading_from_vector,
)


class TestAngles(unittest.TestCase):
    def test_degree_radian_conversion(self):
        self.assertAlmostEqual(degrees_to_radians(180), math.pi)
        self.assertAlmostEqual(radians_to_degrees(math.pi), 180)

    def test_angle_normalization(self):
        self.assertAlmostEqual(
            normalize_angle(3 * math.pi / 2),
            -math.pi / 2
        )

    def test_heading(self):
        self.assertAlmostEqual(heading_from_vector(0, 1), math.pi / 2)

    def test_zero_vector_heading_rejected(self):
        with self.assertRaises(ValueError):
            heading_from_vector(0, 0)


if __name__ == "__main__":
    unittest.main()
