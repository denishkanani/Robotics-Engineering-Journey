"""Reusable geometry utilities for educational robotics projects."""

from .angles import (
    degrees_to_radians,
    radians_to_degrees,
    normalize_angle,
    heading_from_vector,
)
from .vectors import (
    magnitude,
    normalize_vector,
    add_vectors,
    subtract_vectors,
    dot_product,
    project_vector,
    polar_to_cartesian,
)
from .coordinates import (
    relative_vector,
    distance_2d,
    distance_3d,
    bearing_2d,
)
from .rotations import (
    rotation_2d,
    rotation_x,
    rotation_y,
    rotation_z,
    rotation_rpy,
    quaternion_from_axis_angle,
    quaternion_to_rotation_matrix,
)
from .transforms import (
    homogeneous_transform_2d,
    homogeneous_transform_3d,
    compose_transforms,
    inverse_transform,
    transform_point_2d,
    transform_point_3d,
    transform_points_3d,
)
from .pose import Pose2D
from .uncertainty import (
    GaussianEstimate,
    sample_statistics,
    fuse_independent,
    add_gaussian_noise,
)

__all__ = [
    "degrees_to_radians",
    "radians_to_degrees",
    "normalize_angle",
    "heading_from_vector",
    "magnitude",
    "normalize_vector",
    "add_vectors",
    "subtract_vectors",
    "dot_product",
    "project_vector",
    "polar_to_cartesian",
    "relative_vector",
    "distance_2d",
    "distance_3d",
    "bearing_2d",
    "rotation_2d",
    "rotation_x",
    "rotation_y",
    "rotation_z",
    "rotation_rpy",
    "quaternion_from_axis_angle",
    "quaternion_to_rotation_matrix",
    "homogeneous_transform_2d",
    "homogeneous_transform_3d",
    "compose_transforms",
    "inverse_transform",
    "transform_point_2d",
    "transform_point_3d",
    "transform_points_3d",
    "Pose2D",
    "GaussianEstimate",
    "sample_statistics",
    "fuse_independent",
    "add_gaussian_noise",
]
