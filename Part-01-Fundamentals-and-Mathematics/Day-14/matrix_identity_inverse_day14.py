import numpy as np

A = np.array([[4.0, 7.0], [2.0, 6.0]])
I = np.eye(2)
AT = A.T
A_inv = np.linalg.inv(A)

print("IDENTITY, TRANSPOSE AND INVERSE")
print("Original A:\n", A)
print("Identity matrix:\n", I)
print("Transpose A.T:\n", AT)
print("Inverse of A:\n", A_inv)
print("A @ Identity:\n", A @ I)
print("A @ Inverse:\n", A @ A_inv)

assert np.allclose(A @ I, A)
assert np.allclose(A @ A_inv, I)
assert np.allclose(A.T, [[4, 2], [7, 6]])
assert np.isclose(np.linalg.det(A), 10.0)

print("All checks passed.")
