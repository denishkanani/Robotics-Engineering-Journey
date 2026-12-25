# Day 4 - Robot Pose

import math

# Robot position in world coordinates
robot_x = 3.0
robot_y = 2.0

# Robot orientation in degrees
theta_degrees = 90

# Convert degrees to radians
theta_radians = math.radians(theta_degrees)

# Display robot pose
print("ROBOT POSE")

print("X Position:", robot_x, "meters")
print("Y Position:", robot_y, "meters")

print("Orientation:", theta_degrees, "degrees")

print("Orientation:", round(theta_radians, 4), "radians")

print("\nFinal Robot Pose:")

print(
    "(",
    robot_x,
    ",",
    robot_y,
    ",",
    round(theta_radians, 4),
    ")"
)
