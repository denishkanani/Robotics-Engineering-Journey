import numpy as np

# Paired measurements from two data channels.
x = np.array([1, 2, 3, 4, 5], dtype=float)
y = np.array([2, 4, 5, 8, 10], dtype=float)

covariance_matrix = np.cov(x, y, ddof=1)
correlation_matrix = np.corrcoef(x, y)

covariance = covariance_matrix[0, 1]
correlation = correlation_matrix[0, 1]

print("COVARIANCE AND CORRELATION")
print("X readings:", x)
print("Y readings:", y)
print("Sample covariance matrix:\n", covariance_matrix)
print("Correlation matrix:\n", correlation_matrix)
print("Covariance:", covariance)
print("Correlation:", correlation)

assert covariance_matrix.shape == (2, 2)
assert np.isclose(covariance, 5.0)
assert np.isclose(covariance_matrix[0, 0], 2.5)
assert np.isclose(covariance_matrix[1, 1], 10.2)
assert 0.9 < correlation <= 1.0

print("All checks passed.")
