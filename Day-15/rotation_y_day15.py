import numpy as np

angle_degrees = 90.0
theta = np.deg2rad(angle_degrees)

Ry = np.array([
    [np.cos(theta),  0.0, np.sin(theta)],
    [0.0,            1.0, 0.0],
    [-np.sin(theta), 0.0, np.cos(theta)]
])

point = np.array([1.0, 2.0, 3.0])
rotated = Ry @ point

print("Y-AXIS ROTATION")
print("Angle:", angle_degrees, "degrees")
print("Rotation matrix:\n", np.round(Ry, 4))
print("Original point:", point)
print("Rotated point:", np.round(rotated, 4))

assert np.allclose(rotated, [3.0, 2.0, -1.0])
assert np.allclose(Ry.T @ Ry, np.eye(3))
assert np.isclose(np.linalg.det(Ry), 1.0)

print("All checks passed.")
