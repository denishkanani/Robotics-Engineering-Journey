import numpy as np

def rotation_x(degrees):
    a = np.deg2rad(degrees)
    return np.array([
        [1.0, 0.0, 0.0],
        [0.0, np.cos(a), -np.sin(a)],
        [0.0, np.sin(a),  np.cos(a)]
    ])

def rotation_y(degrees):
    a = np.deg2rad(degrees)
    return np.array([
        [np.cos(a), 0.0, np.sin(a)],
        [0.0, 1.0, 0.0],
        [-np.sin(a), 0.0, np.cos(a)]
    ])

def rotation_z(degrees):
    a = np.deg2rad(degrees)
    return np.array([
        [np.cos(a), -np.sin(a), 0.0],
        [np.sin(a),  np.cos(a), 0.0],
        [0.0, 0.0, 1.0]
    ])

# Adopted convention: apply roll, then pitch, then yaw.
roll = 90.0
pitch = 90.0
yaw = 90.0

Rx = rotation_x(roll)
Ry = rotation_y(pitch)
Rz = rotation_z(yaw)

R = Rz @ Ry @ Rx

point = np.array([1.0, 2.0, 3.0])
rotated = R @ point
recovered = R.T @ rotated

print("ROLL, PITCH AND YAW")
print("Roll:", roll, "degrees")
print("Pitch:", pitch, "degrees")
print("Yaw:", yaw, "degrees")
print("Combined rotation matrix:\n", np.round(R, 4))
print("Original point:", point)
print("Rotated point:", np.round(rotated, 4))
print("Recovered point:", np.round(recovered, 4))

assert np.allclose(rotated, [3.0, 2.0, -1.0])
assert np.allclose(recovered, point)
assert np.allclose(R.T @ R, np.eye(3))
assert np.isclose(np.linalg.det(R), 1.0)

print("All checks passed.")
