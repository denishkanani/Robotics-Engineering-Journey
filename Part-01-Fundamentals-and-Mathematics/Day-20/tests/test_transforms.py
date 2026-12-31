import math
import unittest
import numpy as np

from robot_geometry_toolkit import (
    rotation_2d,
    rotation_z,
    homogeneous_transform_2d,
    homogeneous_transform_3d,
    compose_transforms,
    inverse_transform,
    transform_point_2d,
    transform_point_3d,
    transform_points_3d,
)


class TestTransforms(unittest.TestCase):
    def test_2d_transform_and_inverse(self):
        T = homogeneous_transform_2d(2, 1, math.pi / 2)
        result = transform_point_2d(T, [3, 0])
        self.assertTrue(np.allclose(result, [2, 4]))

        recovered = transform_point_2d(inverse_transform(T), result)
        self.assertTrue(np.allclose(recovered, [3, 0]))

    def test_3d_transform(self):
        T = homogeneous_transform_3d(
            rotation_z(math.pi / 2),
            [2, 1, 0]
        )
        result = transform_point_3d(T, [3, 0, 0])
        self.assertTrue(np.allclose(result, [2, 4, 0]))

    def test_composition(self):
        first = homogeneous_transform_2d(1, 0, math.pi / 2)
        second = homogeneous_transform_2d(2, 0, 0)
        combined = compose_transforms(first, second)
        result = transform_point_2d(combined, [0, 0])
        self.assertTrue(np.allclose(result, [1, 2]))

    def test_batch_transform(self):
        T = homogeneous_transform_3d(np.eye(3), [1, 2, 3])
        result = transform_points_3d(T, [[0, 0, 0], [1, 1, 1]])
        self.assertTrue(np.allclose(result, [[1, 2, 3], [2, 3, 4]]))

    def test_rotation_is_orthogonal(self):
        R = rotation_2d(math.pi / 4)
        self.assertTrue(np.allclose(R.T @ R, np.eye(2)))


if __name__ == "__main__":
    unittest.main()
