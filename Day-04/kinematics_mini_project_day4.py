import math

# ROBOT CONFIGURATION
wheel_radius = 0.05
wheel_base = 0.40
time_step = 2.0

# INITIAL ROBOT POSE
robot_x = 0.0
robot_y = 0.0
theta = 0.0

def rpm_to_speed(rpm):
    """Convert wheel RPM into linear speed in m/s."""
    circumference = 2 * math.pi * wheel_radius
    speed = (circumference * rpm) / 60
    return speed

def update_robot(left_rpm, right_rpm):
    """Calculate robot movement and update its pose."""
    global robot_x, robot_y, theta

    # Convert wheel RPM into wheel linear speeds
    left_speed = rpm_to_speed(left_rpm)
    right_speed = rpm_to_speed(right_rpm)

    # Differential drive kinematics
    linear_velocity = (right_speed + left_speed) / 2
    angular_velocity = (right_speed - left_speed) / wheel_base

    # Calculate movement during this time step
    distance = linear_velocity * time_step
    heading_change = angular_velocity * time_step

    # Midpoint integration for a better position estimate
    middle_heading = theta + (heading_change / 2)
    robot_x += distance * math.cos(middle_heading)
    robot_y += distance * math.sin(middle_heading)
    theta += heading_change

    # Keep angle between -180 and +180 degrees
    theta = math.atan2(math.sin(theta), math.cos(theta))

    return left_speed, right_speed, linear_velocity, angular_velocity

# ROBOT MOVEMENT SCENARIOS
scenarios = [
    ("Move Straight", 60, 60),
    ("Turn Left", 60, 80),
    ("Turn Right", 80, 60),
    ("Rotate Left", -30, 30),
    ("Move Backward", -60, -60)
]

print("DIFFERENTIAL DRIVE ROBOT SIMULATOR")
print("Initial Pose: (0.0, 0.0, 0.0)")
print("=" * 45)

for movement, left_rpm, right_rpm in scenarios:
    left_speed, right_speed, linear_v, angular_v = update_robot(left_rpm, right_rpm)

    print("\nMovement:", movement)
    print("Left Wheel RPM:", left_rpm)
    print("Right Wheel RPM:", right_rpm)
    print("Left Wheel Speed:", round(left_speed, 4), "m/s")
    print("Right Wheel Speed:", round(right_speed, 4), "m/s")
    print("Robot Linear Velocity:", round(linear_v, 4), "m/s")
    print("Robot Angular Velocity:", round(angular_v, 4), "rad/s")
    print("X Position:", round(robot_x, 4), "m")
    print("Y Position:", round(robot_y, 4), "m")
    print("Heading:", round(math.degrees(theta), 2), "degrees")
    print("Robot Pose:", (round(robot_x, 4), round(robot_y, 4), round(math.degrees(theta), 2)))

print("\nRobot Kinematics Simulation Completed!")