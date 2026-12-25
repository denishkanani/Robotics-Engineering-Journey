# Day 4 - Wheel RPM and Distance Calculation

import math

# Robot dimensions
wheel_radius = 0.05
track_width = 0.4

# Simulation time
time_seconds = 10

# Calculate wheel circumference
circumference = 2 * math.pi * wheel_radius


# Different wheel RPM scenarios
scenarios = [

    {
        "name": "Straight Movement",
        "left_rpm": 60,
        "right_rpm": 60
    },

    {
        "name": "Left Turn",
        "left_rpm": 60,
        "right_rpm": 80
    },

    {
        "name": "Right Turn",
        "left_rpm": 80,
        "right_rpm": 60
    },

    {
        "name": "Robot Stop",
        "left_rpm": 0,
        "right_rpm": 0
    }
]


print("WHEEL RPM AND DISTANCE CALCULATION")

print("Wheel Radius:", wheel_radius, "meters")
print("Wheel Circumference:", round(circumference, 4), "meters")


# Process each scenario
for scenario in scenarios:

    left_rpm = scenario["left_rpm"]
    right_rpm = scenario["right_rpm"]

    # Convert RPM to revolutions per second
    left_revolutions_per_sec = left_rpm / 60
    right_revolutions_per_sec = right_rpm / 60

    # Calculate wheel linear velocities
    left_speed = (
        circumference * left_revolutions_per_sec
    )

    right_speed = (
        circumference * right_revolutions_per_sec
    )

    # Robot linear velocity
    robot_speed = (left_speed + right_speed) / 2

    # Robot angular velocity
    angular_velocity = (
        right_speed - left_speed
    ) / track_width

    # Calculate wheel revolutions
    left_revolutions = left_revolutions_per_sec * time_seconds
    right_revolutions = right_revolutions_per_sec * time_seconds

    # Distance travelled by each wheel
    left_distance = circumference * left_revolutions
    right_distance = circumference * right_revolutions

    # Robot center path distance
    robot_distance = robot_speed * time_seconds

    # Display results
    print("\n----------------------------")

    print("Scenario:", scenario["name"])

    print("Left Wheel RPM:", left_rpm)
    print("Right Wheel RPM:", right_rpm)

    print("Left Wheel Speed:", round(left_speed, 4), "m/s")
    print("Right Wheel Speed:", round(right_speed, 4), "m/s")

    print("Left Wheel Revolutions:", round(left_revolutions, 2))
    print("Right Wheel Revolutions:", round(right_revolutions, 2))

    print("Left Wheel Distance:", round(left_distance, 4), "meters")
    print("Right Wheel Distance:", round(right_distance, 4), "meters")

    print("Robot Linear Velocity:", round(robot_speed, 4), "m/s")

    print("Robot Angular Velocity:", round(angular_velocity, 4), "rad/s")

    print("Robot Center Path Distance:", round(robot_distance, 4), "meters")


print("\nWheel RPM Calculation Completed!")
