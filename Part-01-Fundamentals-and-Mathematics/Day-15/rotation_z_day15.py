import numpy as np

angle_degrees = 90.0
theta = np.deg2rad(angle_degrees)

Rz = np.array([
    [np.cos(theta), -np.sin(theta), 0.0],
    [np.sin(theta),  np.cos(theta), 0.0],
    [0.0,            0.0,           1.0]
])

point = np.array([1.0, 2.0, 3.0])
rotated = Rz @ point

print("Z-AXIS ROTATION")
print("Angle:", angle_degrees, "degrees")
print("Rotation matrix:\n", np.round(Rz, 4))
print("Original point:", point)
print("Rotated point:", np.round(rotated, 4))

assert np.allclose(rotated, [-2.0, 1.0, 3.0])
assert np.allclose(Rz.T @ Rz, np.eye(3))
assert np.isclose(np.linalg.det(Rz), 1.0)

print("All checks passed.")
