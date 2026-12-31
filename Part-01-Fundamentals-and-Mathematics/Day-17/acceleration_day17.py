import numpy as np

times = np.array([0., 1., 2., 3., 4.])

# Sampled velocity for constant acceleration of 2 m/s^2.
velocities = 2.0 * times

# Differentiate velocity to estimate acceleration.
estimated_acceleration = np.gradient(velocities, times)

print("NUMERICAL ACCELERATION")
print("Times:", times)
print("Velocity samples:", velocities)
print("Estimated acceleration:", estimated_acceleration, "m/s^2")
print("Average acceleration:", np.mean(estimated_acceleration), "m/s^2")

assert np.allclose(estimated_acceleration, [2., 2., 2., 2., 2.])
assert np.isclose(np.mean(estimated_acceleration), 2.0)

print("All checks passed.")
