import numpy as np

times = np.array([0., 1., 2., 3.])
velocities = np.array([0., 1., 2., 3.])

dt = np.diff(times)

# Left rectangular approximation.
left_rectangle = np.sum(velocities[:-1] * dt)

# Trapezoidal approximation.
trapezoidal_distance = np.sum(
    0.5 * (velocities[:-1] + velocities[1:]) * dt
)

print("NUMERICAL INTEGRATION")
print("Times:", times)
print("Velocity samples:", velocities)
print("Left rectangle estimate:", left_rectangle, "m")
print("Trapezoidal estimate:", trapezoidal_distance, "m")

assert np.isclose(left_rectangle, 3.0)
assert np.isclose(trapezoidal_distance, 4.5)

print("All checks passed.")
