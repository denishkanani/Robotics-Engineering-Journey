"""Homogeneous transformations for 2D and 3D coordinate frames."""

import numpy as np
from .rotations import rotation_2d


def homogeneous_transform_2d(x: float, y: float, heading_rad: float) -> np.ndarray:
    """Build a 3x3 transform from a 2D pose."""
    T = np.eye(3)
    T[:2, :2] = rotation_2d(heading_rad)
    T[:2, 2] = [x, y]
    return T


def homogeneous_transform_3d(rotation, translation) -> np.ndarray:
    """Build a 4x4 transform from a 3x3 rotation and 3D translation."""
    R = np.asarray(rotation, dtype=float)
    t = np.asarray(translation, dtype=float)

    if R.shape != (3, 3) or t.shape != (3,):
        raise ValueError("Expected a 3x3 rotation and 3D translation.")
    if not np.all(np.isfinite(R)) or not np.all(np.isfinite(t)):
        raise ValueError("Transform values must be finite.")
    if not np.allclose(R.T @ R, np.eye(3), atol=1e-7):
        raise ValueError("Rotation matrix must be orthogonal.")
    if not np.isclose(np.linalg.det(R), 1.0, atol=1e-7):
        raise ValueError("Rotation matrix determinant must be +1.")

    T = np.eye(4)
    T[:3, :3] = R
    T[:3, 3] = t
    return T


def _validate_transform(transform):
    T = np.asarray(transform, dtype=float)

    if T.shape not in ((3, 3), (4, 4)):
        raise ValueError("Expected a 3x3 or 4x4 homogeneous transform.")
    if not np.all(np.isfinite(T)):
        raise ValueError("Transform must contain finite values.")

    expected_last_row = np.zeros(T.shape[0])
    expected_last_row[-1] = 1.0
    if not np.allclose(T[-1], expected_last_row):
        raise ValueError("Invalid homogeneous transformation last row.")

    return T


def compose_transforms(*transforms) -> np.ndarray:
    """Compose transforms in written order for column vectors."""
    if not transforms:
        raise ValueError("Provide at least one transformation.")

    result = _validate_transform(transforms[0]).copy()

    for transform in transforms[1:]:
        next_transform = _validate_transform(transform)
        if next_transform.shape != result.shape:
            raise ValueError("All transforms must have the same dimensions.")
        result = result @ next_transform

    return result


def inverse_transform(transform) -> np.ndarray:
    """Calculate the inverse of a homogeneous transformation."""
    return np.linalg.inv(_validate_transform(transform))


def transform_point_2d(transform, point) -> np.ndarray:
    """Transform one 2D point."""
    T = _validate_transform(transform)
    p = np.asarray(point, dtype=float)

    if T.shape != (3, 3) or p.shape != (2,):
        raise ValueError("Expected a 3x3 transform and a 2D point.")

    result = T @ np.array([p[0], p[1], 1.0])
    return result[:2] / result[2]


def transform_point_3d(transform, point) -> np.ndarray:
    """Transform one 3D point."""
    T = _validate_transform(transform)
    p = np.asarray(point, dtype=float)

    if T.shape != (4, 4) or p.shape != (3,):
        raise ValueError("Expected a 4x4 transform and a 3D point.")

    result = T @ np.array([p[0], p[1], p[2], 1.0])
    return result[:3] / result[3]


def transform_points_3d(transform, points) -> np.ndarray:
    """Transform an array of 3D points with shape (N, 3)."""
    T = _validate_transform(transform)
    values = np.asarray(points, dtype=float)

    if T.shape != (4, 4) or values.ndim != 2 or values.shape[1] != 3:
        raise ValueError("Expected a 4x4 transform and points with shape (N, 3).")

    homogeneous = np.column_stack((values, np.ones(values.shape[0])))
    transformed = (T @ homogeneous.T).T
    return transformed[:, :3] / transformed[:, 3, np.newaxis]
