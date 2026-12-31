import numpy as np

angle_degrees = 90.0
theta = np.deg2rad(angle_degrees)

Rx = np.array([
    [1.0, 0.0, 0.0],
    [0.0, np.cos(theta), -np.sin(theta)],
    [0.0, np.sin(theta),  np.cos(theta)]
])

point = np.array([1.0, 2.0, 3.0])
rotated = Rx @ point

print("X-AXIS ROTATION")
print("Angle:", angle_degrees, "degrees")
print("Rotation matrix:\n", np.round(Rx, 4))
print("Original point:", point)
print("Rotated point:", np.round(rotated, 4))

assert np.allclose(rotated, [1.0, -3.0, 2.0])
assert np.allclose(Rx.T @ Rx, np.eye(3))
assert np.isclose(np.linalg.det(Rx), 1.0)

print("All checks passed.")
