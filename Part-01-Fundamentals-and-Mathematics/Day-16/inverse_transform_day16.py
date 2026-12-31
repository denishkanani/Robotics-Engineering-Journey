import numpy as np

angle = np.deg2rad(30)

R = np.array([
    [np.cos(angle), -np.sin(angle), 0.0],
    [np.sin(angle),  np.cos(angle), 0.0],
    [0.0, 0.0, 1.0]
])

t = np.array([2.0, 3.0, 1.0])

T = np.eye(4)
T[:3, :3] = R
T[:3, 3] = t

# Analytical inverse for a rigid transformation.
T_inverse_formula = np.eye(4)
T_inverse_formula[:3, :3] = R.T
T_inverse_formula[:3, 3] = -R.T @ t

# NumPy's general matrix inverse.
T_inverse_numpy = np.linalg.inv(T)

point_robot = np.array([4.0, -1.0, 2.0, 1.0])
point_world = T @ point_robot
point_robot_recovered = T_inverse_formula @ point_world

print("INVERSE TRANSFORMATION")
print("Original transform:\n", np.round(T, 4))
print("Inverse transform:\n", np.round(T_inverse_formula, 4))
print("World point:", np.round(point_world, 4))
print("Recovered robot point:", np.round(point_robot_recovered, 4))
print("T inverse multiplied by T:\n", np.round(T_inverse_formula @ T, 4))

assert np.allclose(T_inverse_formula, T_inverse_numpy)
assert np.allclose(T_inverse_formula @ T, np.eye(4))
assert np.allclose(point_robot_recovered, point_robot)

print("All checks passed.")
