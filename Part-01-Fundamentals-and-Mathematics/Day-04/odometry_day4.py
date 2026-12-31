# Day 4 - Robot Odometry Simulation

import math

# Robot dimensions
wheel_radius = 0.05
wheel_base = 0.4

# Encoder resolution
ticks_per_rev = 360

# Initial robot pose
robot_x = 0.0
robot_y = 0.0
theta = 0.0


# Convert encoder ticks into wheel distance
def ticks_to_distance(ticks):

    revolutions = ticks / ticks_per_rev

    distance = (
        revolutions
        * 2
        * math.pi
        * wheel_radius
    )

    return distance


# Encoder movement scenarios
scenarios = [

    {
        "name": "Move Straight",
        "left_ticks": 360,
        "right_ticks": 360
    },

    {
        "name": "Turn Left",
        "left_ticks": 180,
        "right_ticks": 360
    },

    {
        "name": "Move Forward Again",
        "left_ticks": 360,
        "right_ticks": 360
    },

    {
        "name": "Move Backward",
        "left_ticks": -90,
        "right_ticks": -90
    }
]


print("ROBOT ODOMETRY SIMULATION")

print("Initial Pose:", (robot_x, robot_y, theta))


# Process each encoder reading
for cycle, scenario in enumerate(scenarios, start=1):

    left_ticks = scenario["left_ticks"]
    right_ticks = scenario["right_ticks"]

    # Convert ticks into wheel distances
    left_distance = ticks_to_distance(left_ticks)
    right_distance = ticks_to_distance(right_ticks)

    # Calculate robot center movement
    delta_s = (
        left_distance + right_distance
    ) / 2

    # Calculate orientation change
    delta_theta = (
        right_distance - left_distance
    ) / wheel_base

    # Midpoint heading
    heading_mid = theta + delta_theta / 2

    # Calculate new X position
    robot_x += delta_s * math.cos(heading_mid)

    # Calculate new Y position
    robot_y += delta_s * math.sin(heading_mid)

    # Update orientation
    theta += delta_theta

    # Normalize angle
    theta = math.atan2(
        math.sin(theta),
        math.cos(theta)
    )

    # Convert angle into degrees
    theta_degrees = math.degrees(theta)

    # Display results
    print("\n----------------------------")

    print("Cycle:", cycle)
    print("Movement:", scenario["name"])

    print("Left Encoder Ticks:", left_ticks)
    print("Right Encoder Ticks:", right_ticks)

    print("Left Wheel Distance:", round(left_distance, 4), "m")
    print("Right Wheel Distance:", round(right_distance, 4), "m")

    print("Robot Center Movement:", round(delta_s, 4), "m")

    print("Heading Change:", round(
        math.degrees(delta_theta), 2
    ), "degrees")

    print("X Position:", round(robot_x, 4), "m")
    print("Y Position:", round(robot_y, 4), "m")

    print("Theta:", round(theta_degrees, 2), "degrees")

    print(
        "Robot Pose:",
        (
            round(robot_x, 4),
            round(robot_y, 4),
            round(theta_degrees, 2)
        )
    )


print("\nRobot Odometry Simulation Completed!")

print(
    "Final Pose:",
    (
        round(robot_x, 4),
        round(robot_y, 4),
        round(math.degrees(theta), 2)
    )
)
