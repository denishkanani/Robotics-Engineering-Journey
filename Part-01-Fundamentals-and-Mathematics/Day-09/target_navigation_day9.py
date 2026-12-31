
import math

print("ROBOT TARGET NAVIGATION")
print("-----------------------")

# Robot position and heading
robot_x = 4.0
robot_y = 2.0
robot_heading = 90.0

# Target position
target_x = 10.0
target_y = 6.0

# Calculate target position relative to robot
dx = target_x - robot_x
dy = target_y - robot_y

# Calculate distance
distance = math.hypot(dx, dy)

print("\nROBOT INFORMATION")
print("-----------------")
print(f"Robot Position: ({robot_x}, {robot_y})")
print(f"Current Heading: {robot_heading:.3f} degrees")

print("\nTARGET INFORMATION")
print("------------------")
print(f"Target Position: ({target_x}, {target_y})")
print(f"X Difference: {dx:.3f} m")
print(f"Y Difference: {dy:.3f} m")
print(f"Target Distance: {distance:.3f} m")

if distance < 1e-9:

    print("\nRobot has reached the target!")

else:

    # Global mathematical direction
    target_direction = math.degrees(
        math.atan2(dy, dx)
    ) % 360

    # Compass bearing
    compass_bearing = (90 - target_direction) % 360

    # Shortest relative heading error
    heading_error = (
        target_direction - robot_heading + 180
    ) % 360 - 180

    print("\nNAVIGATION RESULTS")
    print("------------------")
    print(f"Target Direction: {target_direction:.3f} degrees")
    print(f"Compass Bearing: {compass_bearing:.3f} degrees")
    print(f"Heading Error: {heading_error:.3f} degrees")

    if heading_error > 0:
        print("Action: TURN LEFT")

    elif heading_error < 0:
        print("Action: TURN RIGHT")

    else:
        print("Action: MOVE FORWARD")

print("\nNavigation Calculation Completed!")
