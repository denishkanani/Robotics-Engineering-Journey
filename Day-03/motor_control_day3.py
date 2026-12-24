# Day 3 - Differential Drive Robot Control

# Distance between two wheels in meters
track_width = 0.4


# Function to calculate robot movement
def calculate_robot_motion(left_speed, right_speed):

    # Linear velocity
    linear_velocity = (right_speed + left_speed) / 2

    # Angular velocity
    angular_velocity = (
        right_speed - left_speed
    ) / track_width

    return linear_velocity, angular_velocity


# Different robot movement scenarios
scenarios = [

    {
        "name": "Straight Movement",
        "left": 0.2,
        "right": 0.2
    },

    {
        "name": "Left Turn",
        "left": 0.1,
        "right": 0.3
    },

    {
        "name": "Right Turn",
        "left": 0.3,
        "right": 0.1
    },

    {
        "name": "Rotate Left In Place",
        "left": -0.2,
        "right": 0.2
    },

    {
        "name": "Robot Stop",
        "left": 0.0,
        "right": 0.0
    }
]


# Process every scenario
for scenario in scenarios:

    name = scenario["name"]

    left_speed = scenario["left"]
    right_speed = scenario["right"]

    # Calculate velocities
    linear, angular = calculate_robot_motion(
        left_speed,
        right_speed
    )

    # Convert angular velocity to degrees per second
    angular_degrees = angular * 180 / 3.141592653589793

    # Decide robot movement
    if left_speed == 0 and right_speed == 0:
        action = "STOP"

    elif linear == 0 and angular > 0:
        action = "ROTATE LEFT IN PLACE"

    elif linear == 0 and angular < 0:
        action = "ROTATE RIGHT IN PLACE"

    elif angular > 0:
        action = "MOVE AND TURN LEFT"

    elif angular < 0:
        action = "MOVE AND TURN RIGHT"

    else:
        action = "MOVE STRAIGHT"

    # Display results
    print("\n----------------------------")

    print("Scenario:", name)

    print("Left Wheel Speed:", left_speed, "m/s")

    print("Right Wheel Speed:", right_speed, "m/s")

    print("Linear Velocity:", round(linear, 3), "m/s")

    print("Angular Velocity:", round(angular, 3), "rad/s")

    print("Angular Velocity:", round(angular_degrees, 2), "degrees/s")

    print("Robot Action:", action)


print("\nMotor Control Simulation Completed!")
