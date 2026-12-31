import unittest
import numpy as np

from robot_geometry_toolkit import (
    magnitude,
    normalize_vector,
    add_vectors,
    subtract_vectors,
    dot_product,
    project_vector,
    polar_to_cartesian,
)


class TestVectors(unittest.TestCase):
    def test_magnitude(self):
        self.assertAlmostEqual(magnitude([3, 4]), 5)
        self.assertAlmostEqual(magnitude([2, 3, 6]), 7)

    def test_normalization(self):
        self.assertTrue(np.allclose(normalize_vector([3, 4]), [0.6, 0.8]))

    def test_zero_vector_rejected(self):
        with self.assertRaises(ValueError):
            normalize_vector([0, 0])

    def test_add_subtract_and_dot(self):
        self.assertTrue(np.allclose(add_vectors([1, 2], [3, 4]), [4, 6]))
        self.assertTrue(np.allclose(subtract_vectors([4, 6], [3, 4]), [1, 2]))
        self.assertAlmostEqual(dot_product([1, 2], [3, 4]), 11)

    def test_projection_and_polar_conversion(self):
        self.assertTrue(np.allclose(project_vector([3, 4], [1, 0]), [3, 0]))
        self.assertTrue(np.allclose(polar_to_cartesian(2, 0), [2, 0]))


if __name__ == "__main__":
    unittest.main()
