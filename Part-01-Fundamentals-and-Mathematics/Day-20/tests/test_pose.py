import math
import unittest
import numpy as np

from robot_geometry_toolkit import Pose2D


class TestPose(unittest.TestCase):
    def setUp(self):
        self.robot = Pose2D(2, 1, math.pi / 2)

    def test_local_to_world(self):
        result = self.robot.local_to_world([3, 0])
        self.assertTrue(np.allclose(result, [2, 4]))

    def test_world_to_local(self):
        result = self.robot.world_to_local([2, 4])
        self.assertTrue(np.allclose(result, [3, 0]))

    def test_distance_and_bearing_to_target(self):
        self.assertAlmostEqual(self.robot.distance_to([2, 4]), 3)
        self.assertAlmostEqual(self.robot.bearing_to([2, 4]), 0)

    def test_inverse_pose(self):
        inverse = self.robot.inverse()
        origin = inverse.local_to_world([2, 4])
        self.assertTrue(np.allclose(origin, [3, 0]))

    def test_pose_composition(self):
        first = Pose2D(1, 0, math.pi / 2)
        relative = Pose2D(2, 0, 0)
        combined = first.compose(relative)
        self.assertAlmostEqual(combined.x, 1)
        self.assertAlmostEqual(combined.y, 2)
        self.assertAlmostEqual(combined.heading_rad, math.pi / 2)


if __name__ == "__main__":
    unittest.main()
