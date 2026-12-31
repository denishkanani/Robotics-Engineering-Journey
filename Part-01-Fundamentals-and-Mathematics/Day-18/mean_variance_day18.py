import numpy as np

readings = np.array([1.8, 2.0, 2.1, 1.9, 2.2])

mean = np.mean(readings)
population_variance = np.var(readings)
population_std = np.std(readings)

sample_variance = np.var(readings, ddof=1)
sample_std = np.std(readings, ddof=1)

print("MEAN, VARIANCE AND STANDARD DEVIATION")
print("Sensor readings:", readings)
print("Mean:", mean, "m")
print("Population variance:", population_variance, "m^2")
print("Population std:", population_std, "m")
print("Sample variance:", sample_variance, "m^2")
print("Sample std:", sample_std, "m")

assert np.isclose(mean, 2.0)
assert np.isclose(population_variance, 0.02)
assert np.isclose(population_std, np.sqrt(0.02))
assert np.isclose(sample_variance, 0.025)
assert np.isclose(sample_std, np.sqrt(0.025))

print("All checks passed.")
