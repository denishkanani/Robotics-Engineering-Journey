import numpy as np

# Differential-drive robot parameters
wheel_radius = 0.05       # metres
wheel_separation = 0.30   # metres

# Matrix converts [left wheel speed, right wheel speed]
# into [forward velocity, angular velocity].
kinematics_matrix = np.array([
    [wheel_radius / 2, wheel_radius / 2],
    [-wheel_radius / wheel_separation, wheel_radius / wheel_separation]
])

# One measurement: [left, right] in radians/second
wheel_speeds = np.array([8.0, 12.0])

robot_velocity = kinematics_matrix @ wheel_speeds

linear_velocity = robot_velocity[0]
angular_velocity = robot_velocity[1]

# Several measurements in rows
wheel_samples = np.array([
    [8.0, 12.0],
    [10.0, 10.0],
    [12.0, 8.0]
])

# Each sample is a row, so multiply by the transpose of the matrix.
robot_samples = wheel_samples @ kinematics_matrix.T

print("ROBOT WHEEL MATRIX MINI PROJECT")
print("Kinematics matrix:\n", kinematics_matrix)
print("Wheel speeds [left, right]:", wheel_speeds)
print(f"Forward velocity: {linear_velocity:.3f} m/s")
print(f"Angular velocity: {angular_velocity:.3f} rad/s")

print("\nBatch wheel samples:\n", wheel_samples)
print("Robot outputs [linear, angular]:\n", robot_samples)

assert kinematics_matrix.shape == (2, 2)
assert np.allclose(robot_velocity, [0.5, 2.0 / 3.0])
assert np.allclose(
    robot_samples,
    [
        [0.5, 2.0 / 3.0],
        [0.5, 0.0],
        [0.5, -2.0 / 3.0]
    ]
)

print("\nAll robot matrix checks passed.")
