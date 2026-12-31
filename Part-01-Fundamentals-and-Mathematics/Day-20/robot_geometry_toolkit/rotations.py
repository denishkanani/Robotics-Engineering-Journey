"""2D/3D rotation matrices and quaternion conversion."""

import numpy as np
from .vectors import normalize_vector


def rotation_2d(angle_rad: float) -> np.ndarray:
    """Create a counter-clockwise 2D rotation matrix."""
    c = np.cos(angle_rad)
    s = np.sin(angle_rad)
    return np.array([[c, -s], [s, c]], dtype=float)


def rotation_x(angle_rad: float) -> np.ndarray:
    c = np.cos(angle_rad)
    s = np.sin(angle_rad)
    return np.array([
        [1.0, 0.0, 0.0],
        [0.0, c, -s],
        [0.0, s, c]
    ], dtype=float)


def rotation_y(angle_rad: float) -> np.ndarray:
    c = np.cos(angle_rad)
    s = np.sin(angle_rad)
    return np.array([
        [c, 0.0, s],
        [0.0, 1.0, 0.0],
        [-s, 0.0, c]
    ], dtype=float)


def rotation_z(angle_rad: float) -> np.ndarray:
    c = np.cos(angle_rad)
    s = np.sin(angle_rad)
    return np.array([
        [c, -s, 0.0],
        [s, c, 0.0],
        [0.0, 0.0, 1.0]
    ], dtype=float)


def rotation_rpy(roll_rad: float, pitch_rad: float, yaw_rad: float) -> np.ndarray:
    """Apply roll, then pitch, then yaw using fixed/world axes convention."""
    return (
        rotation_z(yaw_rad)
        @ rotation_y(pitch_rad)
        @ rotation_x(roll_rad)
    )


def quaternion_from_axis_angle(axis, angle_rad: float) -> np.ndarray:
    """Create a unit quaternion in [w, x, y, z] order."""
    unit_axis = normalize_vector(axis)
    half_angle = angle_rad / 2.0
    return np.concatenate((
        [np.cos(half_angle)],
        unit_axis * np.sin(half_angle)
    ))


def quaternion_to_rotation_matrix(quaternion) -> np.ndarray:
    """Convert [w, x, y, z] quaternion into a 3D rotation matrix."""
    q = np.asarray(quaternion, dtype=float)

    if q.shape != (4,) or not np.all(np.isfinite(q)):
        raise ValueError("Quaternion must contain four finite values.")

    norm = np.linalg.norm(q)
    if norm <= 1e-12:
        raise ValueError("Zero quaternion cannot define a rotation.")

    w, x, y, z = q / norm

    return np.array([
        [1 - 2*(y*y + z*z), 2*(x*y - z*w), 2*(x*z + y*w)],
        [2*(x*y + z*w), 1 - 2*(x*x + z*z), 2*(y*z - x*w)],
        [2*(x*z - y*w), 2*(y*z + x*w), 1 - 2*(x*x + y*y)]
    ], dtype=float)
