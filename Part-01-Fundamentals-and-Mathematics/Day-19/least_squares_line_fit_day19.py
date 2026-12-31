import numpy as np

# Noisy sensor calibration samples.
x = np.array([0., 1., 2., 3., 4., 5.])
y = np.array([1.1, 2.9, 5.2, 6.8, 9.1, 10.9])

# Design matrix for y = m*x + b.
A = np.column_stack((x, np.ones_like(x)))

parameters, residuals, rank, singular_values = np.linalg.lstsq(
    A, y, rcond=None
)

slope, intercept = parameters
predicted = A @ parameters
errors = y - predicted
mse = np.mean(errors ** 2)

print("LEAST SQUARES LINE FIT")
print("Input X:", x)
print("Measured Y:", y)
print("Fitted slope:", slope)
print("Fitted intercept:", intercept)
print("Line: y =", slope, "* x +", intercept)
print("Predictions:", np.round(predicted, 4))
print("Residuals:", np.round(errors, 4))
print("MSE:", mse)
print("Matrix rank:", rank)

assert 1.9 < slope < 2.1
assert 0.9 < intercept < 1.2
assert mse < 0.03
assert rank == 2

print("All checks passed.")
