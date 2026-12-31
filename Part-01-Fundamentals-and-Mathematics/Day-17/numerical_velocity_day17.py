import numpy as np

times = np.array([0., 1., 2., 3., 4.])

# Position samples from x(t) = 0.5 * t^2
positions = 0.5 * times ** 2

# Forward difference estimates each interval's velocity.
forward_velocity = np.diff(positions) / np.diff(times)

# np.gradient uses central differences at interior samples
# and one-sided differences at the endpoints.
estimated_velocity = np.gradient(positions, times)

print("NUMERICAL DIFFERENTIATION")
print("Times:", times)
print("Positions:", positions)
print("Forward interval velocities:", forward_velocity)
print("Velocity at sample times:", estimated_velocity)

assert np.allclose(forward_velocity, [0.5, 1.5, 2.5, 3.5])
assert np.allclose(estimated_velocity, [0.5, 1.0, 2.0, 3.0, 3.5])
assert np.allclose(estimated_velocity[1:-1], [1.0, 2.0, 3.0])

print("All checks passed.")
