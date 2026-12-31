"""Basic 2D and 3D vector operations."""

import numpy as np


def _as_vector(values):
    vector = np.asarray(values, dtype=float)
    if vector.ndim != 1 or vector.size not in (2, 3):
        raise ValueError("Expected a 2D or 3D vector.")
    if not np.all(np.isfinite(vector)):
        raise ValueError("Vector values must be finite.")
    return vector


def magnitude(vector) -> float:
    """Calculate vector length."""
    return float(np.linalg.norm(_as_vector(vector)))


def normalize_vector(vector) -> np.ndarray:
    """Return a unit vector; reject a zero vector."""
    values = _as_vector(vector)
    length = np.linalg.norm(values)
    if length <= 1e-12:
        raise ValueError("Cannot normalize a zero vector.")
    return values / length


def add_vectors(a, b) -> np.ndarray:
    """Add two vectors of the same dimension."""
    first = _as_vector(a)
    second = _as_vector(b)
    if first.shape != second.shape:
        raise ValueError("Vector dimensions must match.")
    return first + second


def subtract_vectors(a, b) -> np.ndarray:
    """Subtract b from a."""
    first = _as_vector(a)
    second = _as_vector(b)
    if first.shape != second.shape:
        raise ValueError("Vector dimensions must match.")
    return first - second


def dot_product(a, b) -> float:
    """Calculate the dot product."""
    first = _as_vector(a)
    second = _as_vector(b)
    if first.shape != second.shape:
        raise ValueError("Vector dimensions must match.")
    return float(np.dot(first, second))


def project_vector(vector, onto) -> np.ndarray:
    """Project vector onto another non-zero vector."""
    values = _as_vector(vector)
    direction = _as_vector(onto)
    if values.shape != direction.shape:
        raise ValueError("Vector dimensions must match.")

    denominator = float(np.dot(direction, direction))
    if denominator <= 1e-12:
        raise ValueError("Cannot project onto a zero vector.")

    return (np.dot(values, direction) / denominator) * direction


def polar_to_cartesian(length: float, angle_rad: float) -> np.ndarray:
    """Convert 2D polar coordinates into x-y components."""
    if length < 0:
        raise ValueError("Length must be non-negative.")
    return np.array([
        length * np.cos(angle_rad),
        length * np.sin(angle_rad)
    ], dtype=float)
