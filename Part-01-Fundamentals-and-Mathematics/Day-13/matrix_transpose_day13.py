import numpy as np

A = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

transposed = A.T
row_sums = np.sum(A, axis=1)
column_sums = np.sum(A, axis=0)

print("MATRIX TRANSPOSE")
print("Original matrix:\n", A)
print("Original shape:", A.shape)
print("Transposed matrix:\n", transposed)
print("Transposed shape:", transposed.shape)
print("Sum of each row:", row_sums)
print("Sum of each column:", column_sums)

assert A.shape == (2, 3)
assert transposed.shape == (3, 2)
assert np.array_equal(transposed, [[1, 4], [2, 5], [3, 6]])
assert np.array_equal(row_sums, [6, 15])
assert np.array_equal(column_sums, [5, 7, 9])

print("All checks passed.")
