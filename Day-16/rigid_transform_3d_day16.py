import numpy as np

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

R = rotation_z(45) @ rotation_y(30)
t = np.array([2.0, -1.0, 0.5])

T = np.eye(4)
T[:3, :3] = R
T[:3, 3] = t

point = np.array([1.0, 2.0, 3.0, 1.0])
transformed = T @ point
recovered = np.linalg.inv(T) @ transformed

print("3D RIGID TRANSFORMATION")
print("Rotation matrix:\n", np.round(R, 4))
print("Translation:", t)
print("4x4 transform:\n", np.round(T, 4))
print("Original point:", point)
print("Transformed point:", np.round(transformed, 4))
print("Recovered point:", np.round(recovered, 4))

assert np.allclose(R.T @ R, np.eye(3))
assert np.isclose(np.linalg.det(R), 1.0)
assert np.allclose(recovered, point)
assert np.allclose(T[3], [0, 0, 0, 1])

print("All checks passed.")
