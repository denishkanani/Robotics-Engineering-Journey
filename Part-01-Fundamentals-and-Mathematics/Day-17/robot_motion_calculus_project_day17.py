import numpy as np

# Robot position samples in a 2D world frame.
times = np.array([0., 1., 2., 3., 4.])
x_positions = 0.5 * times ** 2
y_positions = 0.25 * times ** 2

dt = np.diff(times)

# Interval velocity components from sampled positions.
vx = np.diff(x_positions) / dt
vy = np.diff(y_positions) / dt

# Speed for each sample interval.
speed = np.sqrt(vx ** 2 + vy ** 2)

# Interval distance: speed multiplied by interval duration.
distance_per_interval = speed * dt
cumulative_distance = np.concatenate((
    [0.0],
    np.cumsum(distance_per_interval)
))

# Acceleration from changes in interval velocity.
interval_times = 0.5 * (times[:-1] + times[1:])
acceleration_times = 0.5 * (
    interval_times[:-1] + interval_times[1:]
)
ax = np.diff(vx) / np.diff(interval_times)
ay = np.diff(vy) / np.diff(interval_times)

print("ROBOT MOTION CALCULUS MINI PROJECT")
print("Position times:", times)
print("X positions:", x_positions)
print("Y positions:", y_positions)
print("Interval times:", interval_times)
print("X velocity:", vx, "m/s")
print("Y velocity:", vy, "m/s")
print("Robot speed:", np.round(speed, 4), "m/s")
print("Distance per interval:", np.round(distance_per_interval, 4), "m")
print("Cumulative distance:", np.round(cumulative_distance, 4), "m")
print("Acceleration sample times:", acceleration_times)
print("X acceleration:", ax, "m/s^2")
print("Y acceleration:", ay, "m/s^2")

expected_distance = np.sqrt(8.0 ** 2 + 4.0 ** 2)

assert np.allclose(vx, [0.5, 1.5, 2.5, 3.5])
assert np.allclose(vy, [0.25, 0.75, 1.25, 1.75])
assert np.allclose(ax, [1.0, 1.0, 1.0])
assert np.allclose(ay, [0.5, 0.5, 0.5])
assert np.isclose(cumulative_distance[-1], expected_distance)

print("All mini-project checks passed.")
