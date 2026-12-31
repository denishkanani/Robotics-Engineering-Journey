# Day 4 - Differential Drive Kinematics

import math

# Robot geometry
wheel_radius = 0.05
track_width = 0.4


# Calculate robot velocities
def calculate_kinematics(left_wheel_omega, right_wheel_omega):

    # Convert wheel angular velocity to linear velocity
    left_linear = wheel_radius * left_wheel_omega
    right_linear = wheel_radius * right_wheel_omega

    # Robot linear velocity
    robot_linear = (
        left_linear + right_linear
    ) / 2

    # Robot angular velocity
    robot_angular = (
        right_linear - left_linear
    ) / track_width

    return (
        left_linear,
        right_linear,
        robot_linear,
        robot_angular
    )


# Different wheel movement scenarios
scenarios = [

    {
        "name": "Straight Movement",
        "left": 4.0,
        "right": 4.0
    },

    {
        "name": "Left Turn",
        "left": 4.0,
        "right": 6.0
    },

    {
        "name": "Right Turn",
        "left": 6.0,
        "right": 4.0
    },

    {
        "name": "Rotate Left In Place",
        "left": -4.0,
        "right": 4.0
    },

    {
        "name": "Robot Stop",
        "left": 0.0,
        "right": 0.0
    }
]


# Process every scenario
print("DIFFERENTIAL DRIVE KINEMATICS")

for scenario in scenarios:

    name = scenario["name"]

    left_omega = scenario["left"]
    right_omega = scenario["right"]

    # Calculate velocities
    left_linear, right_linear, robot_linear, robot_angular = (
        calculate_kinematics(
            left_omega,
            right_omega
        )
    )

    # Convert robot angular velocity into degrees/second
    angular_degrees = math.degrees(robot_angular)

    # Determine movement
    if left_omega == 0 and right_omega == 0:
        action = "STOP"

    elif abs(robot_linear) < 0.000001:

        if robot_angular > 0:
            action = "ROTATE LEFT IN PLACE"
        else:
            action = "ROTATE RIGHT IN PLACE"

    elif robot_angular > 0:
        action = "MOVE AND TURN LEFT"

    elif robot_angular < 0:
        action = "MOVE AND TURN RIGHT"

    else:
        action = "MOVE STRAIGHT"

    # Display results
    print("\n----------------------------")

    print("Scenario:", name)

    print("Left Wheel Angular Velocity:", left_omega, "rad/s")
    print("Right Wheel Angular Velocity:", right_omega, "rad/s")

    print("Left Wheel Linear Velocity:", round(left_linear, 3), "m/s")
    print("Right Wheel Linear Velocity:", round(right_linear, 3), "m/s")

    print("Robot Linear Velocity:", round(robot_linear, 3), "m/s")

    print("Robot Angular Velocity:", round(robot_angular, 3), "rad/s")

    print("Angular Velocity:", round(angular_degrees, 2), "degrees/s")

    print("Robot Action:", action)


print("\nDifferential Drive Kinematics Completed!")
