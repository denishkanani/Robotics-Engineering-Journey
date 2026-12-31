import numpy as np

rng = np.random.default_rng(42)

# Standard normal distribution: mean 0, standard deviation 1.
normal = rng.normal(loc=0.0, scale=1.0, size=10000)

# Uniform distribution between -1 and +1.
uniform = rng.uniform(low=-1.0, high=1.0, size=10000)

normal_mean = np.mean(normal)
normal_std = np.std(normal)
uniform_mean = np.mean(uniform)
uniform_std = np.std(uniform)

within_1 = np.mean(np.abs(normal) <= 1.0)
within_2 = np.mean(np.abs(normal) <= 2.0)
within_3 = np.mean(np.abs(normal) <= 3.0)

histogram, edges = np.histogram(
    normal, bins=7, range=(-3.5, 3.5)
)

print("PROBABILITY DISTRIBUTIONS")
print("Normal sample mean:", round(normal_mean, 4))
print("Normal sample std:", round(normal_std, 4))
print("Uniform sample mean:", round(uniform_mean, 4))
print("Uniform sample std:", round(uniform_std, 4))
print("Normal values within 1 sigma:", round(within_1, 4))
print("Normal values within 2 sigma:", round(within_2, 4))
print("Normal values within 3 sigma:", round(within_3, 4))
print("Normal histogram counts:", histogram)

assert abs(normal_mean) < 0.04
assert 0.96 < normal_std < 1.04
assert abs(uniform_mean) < 0.03
assert 0.56 < uniform_std < 0.60
assert abs(within_1 - 0.6827) < 0.02
assert abs(within_2 - 0.9545) < 0.008
assert abs(within_3 - 0.9973) < 0.003

print("All checks passed.")
