import numpy as np

# One value: scalar
scalar = np.array(0.75)

# Two components: vector
velocity = np.array([0.5, 0.2])

# Rows and columns: matrix
robot_data = np.array([
    [1.0, 2.0, 3.0],
    [4.0, 5.0, 6.0]
])

print("SCALAR, VECTOR AND MATRIX")
print("Scalar:", scalar, "| shape:", scalar.shape, "| dimensions:", scalar.ndim)
print("Vector:", velocity, "| shape:", velocity.shape, "| dimensions:", velocity.ndim)
print("Matrix:\n", robot_data)
print("Matrix shape:", robot_data.shape)
print("Matrix dimensions:", robot_data.ndim)

assert scalar.ndim == 0
assert velocity.shape == (2,)
assert robot_data.shape == (2, 3)
assert robot_data.ndim == 2

print("All checks passed.")
