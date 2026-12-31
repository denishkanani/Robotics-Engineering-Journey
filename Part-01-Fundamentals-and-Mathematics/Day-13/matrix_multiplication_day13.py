import numpy as np

# Rectangular matrix multiplication: (2x3) @ (3x2) = (2x2)
A = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

B = np.array([
    [7, 8],
    [9, 10],
    [11, 12]
])

product = A @ B

# Compare element-wise multiplication and matrix multiplication
P = np.array([
    [1, 2],
    [3, 4]
])

Q = np.array([
    [5, 6],
    [7, 8]
])

elementwise = P * Q
matrix_product = P @ Q

print("MATRIX MULTIPLICATION")
print("A shape:", A.shape)
print("B shape:", B.shape)
print("A @ B:\n", product)
print("Output shape:", product.shape)

print("\nP * Q (element-wise):\n", elementwise)
print("P @ Q (matrix multiplication):\n", matrix_product)

assert product.shape == (2, 2)
assert np.array_equal(product, [[58, 64], [139, 154]])
assert np.array_equal(elementwise, [[5, 12], [21, 32]])
assert np.array_equal(matrix_product, [[19, 22], [43, 50]])

print("All checks passed.")
