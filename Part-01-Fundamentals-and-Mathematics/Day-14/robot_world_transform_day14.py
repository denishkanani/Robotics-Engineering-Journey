import numpy as np

# Robot position in the world frame
robot_x, robot_y = 2.0, 1.0
heading_degrees = 90
theta = np.deg2rad(heading_degrees)

# Transform from robot coordinates to world coordinates
T_world_robot = np.array([
    [np.cos(theta), -np.sin(theta), robot_x],
    [np.sin(theta),  np.cos(theta), robot_y],
    [0.0,            0.0,           1.0]
])

# Each column represents one point in the robot frame.
robot_points = np.array([
    [3.0, 0.0, 1.0],
    [0.0, 2.0, 1.0],
    [1.0, 1.0, 1.0]
]).T

world_points = T_world_robot @ robot_points
recovered_points = np.linalg.inv(T_world_robot) @ world_points

print("ROBOT TO WORLD COORDINATE TRANSFORMATION")
print("Robot position:", (robot_x, robot_y))
print("Robot heading:", heading_degrees, "degrees")
print("Transformation matrix:\n", T_world_robot)
print("Robot points (columns):\n", robot_points)
print("World points (columns):\n", world_points)
print("Recovered robot points:\n", recovered_points)

assert np.allclose(world_points[:, 0], [2.0, 4.0, 1.0])
assert np.allclose(world_points[:, 1], [0.0, 1.0, 1.0])
assert np.allclose(world_points[:, 2], [1.0, 2.0, 1.0])
assert np.allclose(recovered_points, robot_points)

print("All checks passed.")
