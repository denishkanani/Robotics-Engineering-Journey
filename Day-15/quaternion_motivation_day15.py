import numpy as np

# Quaternion order used here: [w, x, y, z].
angle_degrees = 90.0
theta = np.deg2rad(angle_degrees)

# Unit rotation axis: Z axis.
axis = np.array([0.0, 0.0, 1.0])
axis = axis / np.linalg.norm(axis)

w = np.cos(theta / 2.0)
xyz = axis * np.sin(theta / 2.0)
q = np.array([w, xyz[0], xyz[1], xyz[2]])

# Convert unit quaternion [w, x, y, z] to a 3D rotation matrix.
w, x, y, z = q

R_from_q = np.array([
    [1 - 2*(y*y + z*z), 2*(x*y - z*w),     2*(x*z + y*w)],
    [2*(x*y + z*w),     1 - 2*(x*x + z*z), 2*(y*z - x*w)],
    [2*(x*z - y*w),     2*(y*z + x*w),     1 - 2*(x*x + y*y)]
])

# Same 90-degree Z rotation built with a rotation matrix.
a = np.deg2rad(angle_degrees)
Rz = np.array([
    [np.cos(a), -np.sin(a), 0.0],
    [np.sin(a),  np.cos(a), 0.0],
    [0.0,        0.0,       1.0]
])

point = np.array([1.0, 0.0, 0.0])
rotated = R_from_q @ point

print("QUATERNION MOTIVATION")
print("Quaternion [w, x, y, z]:", np.round(q, 4))
print("Quaternion norm:", np.linalg.norm(q))
print("Rotation matrix from quaternion:\n", np.round(R_from_q, 4))
print("Point before rotation:", point)
print("Point after rotation:", np.round(rotated, 4))

assert np.isclose(np.linalg.norm(q), 1.0)
assert np.allclose(R_from_q, Rz)
assert np.allclose(rotated, [0.0, 1.0, 0.0])
assert np.allclose(R_from_q.T @ R_from_q, np.eye(3))

print("All checks passed.")
