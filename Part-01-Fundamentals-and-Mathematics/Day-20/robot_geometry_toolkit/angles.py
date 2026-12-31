"""Angle conversion, normalization and heading calculations."""

import math


def degrees_to_radians(degrees: float) -> float:
    """Convert degrees to radians."""
    return math.radians(float(degrees))


def radians_to_degrees(radians: float) -> float:
    """Convert radians to degrees."""
    return math.degrees(float(radians))


def normalize_angle(angle_rad: float) -> float:
    """Normalize an angle to the interval [-pi, pi)."""
    angle = float(angle_rad)
    if not math.isfinite(angle):
        raise ValueError("Angle must be finite.")
    return (angle + math.pi) % (2.0 * math.pi) - math.pi


def heading_from_vector(dx: float, dy: float) -> float:
    """Return the heading of a 2D vector in radians."""
    if math.hypot(dx, dy) <= 1e-12:
        raise ValueError("Heading is undefined for a zero vector.")
    return math.atan2(dy, dx)
