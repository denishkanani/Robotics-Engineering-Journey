# Day 4 - Robot 2D Movement Simulation

import math

# Initial robot position
robot_x = 0.0
robot_y = 0.0

# Initial orientation in radians
theta = 0.0


# Function to update robot pose
def update_pose(x, y, theta, v, omega, dt):

    # Update X position
    new_x = x + v * math.cos(theta) * dt

    # Update Y position
    new_y = y + v * math.sin(theta) * dt

    # Update orientation
    new_theta = theta + omega * dt

    # Normalize angle between -pi and +pi
    new_theta = math.atan2(
        math.sin(new_theta),
        math.cos(new_theta)
    )

    return new_x, new_y, new_theta


# Robot movement commands
movements = [

    {
        "name": "Move Forward 2 Seconds",
        "v": 1.0,
        "omega": 0.0,
        "dt": 2.0
    },

    {
        "name": "Rotate Left 90 Degrees",
        "v": 0.0,
        "omega": math.pi / 2,
        "dt": 1.0
    },

    {
        "name": "Move Forward 3 Seconds",
        "v": 1.0,
        "omega": 0.0,
        "dt": 3.0
    },

    {
        "name": "Rotate Right 45 Degrees",
        "v": 0.0,
        "omega": -math.pi / 2,
        "dt": 0.5
    },

    {
        "name": "Move Forward 1 Second",
        "v": 2.0,
        "omega": 0.0,
        "dt": 1.0
    }
]


# Process all movements
print("ROBOT 2D MOVEMENT SIMULATION")

for movement in movements:

    name = movement["name"]

    v = movement["v"]
    omega = movement["omega"]
    dt = movement["dt"]

    print("\n----------------------------")
    print("Movement:", name)

    # Update robot position
    robot_x, robot_y, theta = update_pose(
        robot_x,
        robot_y,
        theta,
        v,
        omega,
        dt
    )

    # Convert radians to degrees
    theta_degrees = math.degrees(theta)

    print("X Position:", round(robot_x, 3), "meters")
    print("Y Position:", round(robot_y, 3), "meters")

    print("Theta:", round(theta_degrees, 2), "degrees")

    print(
        "Robot Pose:",
        (
            round(robot_x, 3),
            round(robot_y, 3),
            round(theta_degrees, 2)
        )
    )


print("\nFinal Robot Position Completed!")
