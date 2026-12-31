"""A small reusable 2D robot pose class."""

from dataclasses import dataclass
import math
import numpy as np

from .angles import normalize_angle, heading_from_vector
from .coordinates import distance_2d
from .transforms import (
    homogeneous_transform_2d,
    inverse_transform,
    transform_point_2d,
)


@dataclass(frozen=True)
class Pose2D:
    """Robot pose in a 2D world frame; heading is stored in radians."""

    x: float
    y: float
    heading_rad: float

    def __post_init__(self):
        if not all(math.isfinite(float(v)) for v in (self.x, self.y, self.heading_rad)):
            raise ValueError("Pose values must be finite.")
        object.__setattr__(self, "x", float(self.x))
        object.__setattr__(self, "y", float(self.y))
        object.__setattr__(
            self, "heading_rad", normalize_angle(self.heading_rad)
        )

    def to_transform(self) -> np.ndarray:
        """Return the transform from this robot frame into the world frame."""
        return homogeneous_transform_2d(
            self.x, self.y, self.heading_rad
        )

    @classmethod
    def from_transform(cls, transform):
        """Create a pose from a 3x3 homogeneous transformation."""
        T = np.asarray(transform, dtype=float)
        if T.shape != (3, 3):
            raise ValueError("Expected a 3x3 transformation.")
        heading = math.atan2(T[1, 0], T[0, 0])
        return cls(T[0, 2], T[1, 2], heading)

    def local_to_world(self, point):
        """Convert a robot-frame point into world coordinates."""
        return transform_point_2d(self.to_transform(), point)

    def world_to_local(self, point):
        """Convert a world-frame point into this robot's coordinates."""
        return transform_point_2d(
            inverse_transform(self.to_transform()), point
        )

    def compose(self, relative_pose):
        """Compose this pose with another pose expressed in its local frame."""
        if not isinstance(relative_pose, Pose2D):
            raise TypeError("relative_pose must be a Pose2D.")
        combined = self.to_transform() @ relative_pose.to_transform()
        return Pose2D.from_transform(combined)

    def inverse(self):
        """Return the inverse pose transformation."""
        return Pose2D.from_transform(
            inverse_transform(self.to_transform())
        )

    def distance_to(self, world_target) -> float:
        """Calculate straight-line distance to a target in world coordinates."""
        return distance_2d((self.x, self.y), world_target)

    def bearing_to(self, world_target) -> float:
        """Return target bearing relative to the robot's forward direction."""
        local_target = self.world_to_local(world_target)
        return heading_from_vector(
            float(local_target[0]), float(local_target[1])
        )
