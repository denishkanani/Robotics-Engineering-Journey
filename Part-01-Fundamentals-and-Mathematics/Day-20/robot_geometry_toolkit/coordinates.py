"""Coordinate differences, distances and 2D bearings."""

import numpy as np
from .angles import heading_from_vector


def _point(values, dimensions):
    point = np.asarray(values, dtype=float)
    if point.shape != (dimensions,):
        raise ValueError(f"Expected a {dimensions}D point.")
    if not np.all(np.isfinite(point)):
        raise ValueError("Point values must be finite.")
    return point


def relative_vector(origin, target) -> np.ndarray:
    """Return target coordinates relative to origin."""
    first = np.asarray(origin, dtype=float)
    second = np.asarray(target, dtype=float)

    if first.ndim != 1 or second.shape != first.shape:
        raise ValueError("Origin and target dimensions must match.")
    if first.size not in (2, 3):
        raise ValueError("Expected 2D or 3D coordinates.")
    if not np.all(np.isfinite(first)) or not np.all(np.isfinite(second)):
        raise ValueError("Coordinates must be finite.")

    return second - first


def distance_2d(a, b) -> float:
    """Calculate straight-line distance between 2D points."""
    return float(np.linalg.norm(_point(a, 2) - _point(b, 2)))


def distance_3d(a, b) -> float:
    """Calculate straight-line distance between 3D points."""
    return float(np.linalg.norm(_point(a, 3) - _point(b, 3)))


def bearing_2d(origin, target) -> float:
    """Return the direction from origin to target in radians."""
    delta = relative_vector(origin, target)
    if delta.size != 2:
        raise ValueError("Bearing is defined here for 2D points.")
    return heading_from_vector(float(delta[0]), float(delta[1]))
