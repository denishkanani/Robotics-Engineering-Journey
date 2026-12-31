import numpy as np

readings = np.array([
    2.02, 1.98, 2.05, 1.97, 2.01,
    2.04, 1.95, 2.00, 2.03, 1.96
])

mean = np.mean(readings)
std = np.std(readings, ddof=1)
standard_error = std / np.sqrt(len(readings))

# Approximate one-standard-deviation range for individual readings.
lower = mean - std
upper = mean + std

print("SENSOR UNCERTAINTY")
print("Sensor readings:", readings)
print("Mean distance:", mean, "m")
print("Sample standard deviation:", std, "m")
print("Standard error of mean:", standard_error, "m")
print("Mean +/- 1 standard deviation:",
      (lower, upper), "m")

assert 1.98 < mean < 2.02
assert 0.02 < std < 0.05
assert standard_error < std
assert lower < mean < upper

print("All checks passed.")
