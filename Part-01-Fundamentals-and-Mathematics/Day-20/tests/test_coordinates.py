import math
import unittest
import numpy as np

from robot_geometry_toolkit import (
    relative_vector,
    distance_2d,
    distance_3d,
    bearing_2d,
)


class TestCoordinates(unittest.TestCase):
    def test_relative_vector(self):
        self.assertTrue(
            np.allclose(relative_vector([2, 1], [5, 5]), [3, 4])
        )

    def test_distances(self):
        self.assertAlmostEqual(distance_2d([0, 0], [3, 4]), 5)
        self.assertAlmostEqual(distance_3d([0, 0, 0], [1, 2, 2]), 3)

    def test_bearing(self):
        self.assertAlmostEqual(
            bearing_2d([0, 0], [1, 1]),
            math.pi / 4
        )


if __name__ == "__main__":
    unittest.main()
