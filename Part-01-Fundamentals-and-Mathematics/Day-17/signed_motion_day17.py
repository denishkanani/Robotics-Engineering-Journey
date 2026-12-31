import numpy as np

times = np.array([0., 1., 2., 3.])

# Positive velocity: forward; negative velocity: backward.
velocities = np.array([2., 2., -2., -2.])
speeds = np.abs(velocities)
dt = np.diff(times)

displacement = np.sum(
    0.5 * (velocities[:-1] + velocities[1:]) * dt
)

total_distance = np.sum(
    0.5 * (speeds[:-1] + speeds[1:]) * dt
)

print("DISTANCE VS DISPLACEMENT")
print("Times:", times)
print("Signed velocities:", velocities)
print("Displacement:", displacement, "m")
print("Total distance:", total_distance, "m")

assert np.isclose(displacement, 0.0)
assert np.isclose(total_distance, 6.0)

print("All checks passed.")
