import numpy as np

A = np.array([
    [1, 2],
    [3, 4]
])

B = np.array([
    [5, 6],
    [7, 8]
])

addition = A + B
subtraction = A - B
scaled = A * 2

print("MATRIX ADDITION AND SUBTRACTION")
print("Matrix A:\n", A)
print("Matrix B:\n", B)
print("A + B:\n", addition)
print("A - B:\n", subtraction)
print("A multiplied by scalar 2:\n", scaled)

assert np.array_equal(addition, [[6, 8], [10, 12]])
assert np.array_equal(subtraction, [[-4, -4], [-4, -4]])
assert np.array_equal(scaled, [[2, 4], [6, 8]])

print("All checks passed.")
