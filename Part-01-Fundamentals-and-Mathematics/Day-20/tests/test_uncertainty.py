import unittest
import numpy as np

from robot_geometry_toolkit import (
    GaussianEstimate,
    sample_statistics,
    fuse_independent,
    add_gaussian_noise,
)


class TestUncertainty(unittest.TestCase):
    def test_sample_statistics(self):
        mean, variance, std = sample_statistics([1, 2, 3])
        self.assertAlmostEqual(mean, 2)
        self.assertAlmostEqual(variance, 1)
        self.assertAlmostEqual(std, 1)

    def test_confidence_interval(self):
        estimate = GaussianEstimate(2.0, 0.04)
        self.assertTrue(
            np.allclose(estimate.confidence_interval(), [1.8, 2.2])
        )

    def test_sensor_fusion(self):
        fused = fuse_independent([
            GaussianEstimate(2.04, 0.10 ** 2),
            GaussianEstimate(1.96, 0.20 ** 2),
        ])
        self.assertAlmostEqual(fused.mean, 2.024)
        self.assertAlmostEqual(fused.variance, 0.008)

    def test_reproducible_noise(self):
        first = add_gaussian_noise([1, 1, 1], 0.1, seed=10)
        second = add_gaussian_noise([1, 1, 1], 0.1, seed=10)
        self.assertTrue(np.allclose(first, second))


if __name__ == "__main__":
    unittest.main()
