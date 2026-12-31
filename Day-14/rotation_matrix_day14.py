import numpy as np

angle_degrees = 90
theta = np.deg2rad(angle_degrees)

R = np.array([
    [np.cos(theta), -np.sin(theta)],
    [np.sin(theta),  np.cos(theta)]
])

point = np.array([3.0, 0.0])
rotated_point = R @ point

print("2D ROTATION MATRIX")
print("Angle:", angle_degrees, "degrees")
print("Rotation matrix:\n", R)
print("Original point:", point)
print("Rotated point:", rotated_point)
print("R transpose:\n", R.T)
print("R inverse:\n", np.linalg.inv(R))

assert np.allclose(rotated_point, [0.0, 3.0])
assert np.allclose(R.T @ R, np.eye(2))
assert np.allclose(np.linalg.inv(R), R.T)

print("All checks passed.")
