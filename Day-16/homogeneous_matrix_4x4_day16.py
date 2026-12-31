import numpy as np

angle = np.deg2rad(90)

Rz = np.array([
    [np.cos(angle), -np.sin(angle), 0.0],
    [np.sin(angle),  np.cos(angle), 0.0],
    [0.0,            0.0,           1.0]
])

translation = np.array([2.0, -1.0, 0.5])

T = np.eye(4)
T[:3, :3] = Rz
T[:3, 3] = translation

point = np.array([1.0, 0.0, 2.0, 1.0])
transformed = T @ point

print("4x4 HOMOGENEOUS TRANSFORMATION")
print("Rotation:\n", np.round(Rz, 4))
print("Translation:", translation)
print("Transformation matrix:\n", np.round(T, 4))
print("Original homogeneous point:", point)
print("Transformed point:", np.round(transformed, 4))
print("Matrix shape:", T.shape)

assert T.shape == (4, 4)
assert np.allclose(T[3], [0, 0, 0, 1])
assert np.allclose(transformed, [2.0, 0.0, 2.5, 1.0])
assert np.allclose(Rz.T @ Rz, np.eye(3))

print("All checks passed.")
