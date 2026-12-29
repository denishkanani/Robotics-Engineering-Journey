
import math

print("ROBOT 2D DISTANCE CALCULATOR")
print("----------------------------")

# Robot starting position
robot_x = 1.0
robot_y = 2.0

# Target position
target_x = 4.0
target_y = 6.0

# Calculate coordinate differences
dx = target_x - robot_x
dy = target_y - robot_y

# Calculate direct distance
distance = math.hypot(dx, dy)

print("\nROBOT INFORMATION")
print("-----------------")
print(f"Robot Position: ({robot_x}, {robot_y})")
print(f"Target Position: ({target_x}, {target_y})")

print("\nDISTANCE CALCULATION")
print("--------------------")
print(f"X Difference: {dx:.3f} m")
print(f"Y Difference: {dy:.3f} m")
print(f"Direct Distance: {distance:.3f} m")

# Check whether robot reached target
if distance < 0.001:
    print("\nRobot has reached the target!")
else:
    print("\nRobot has not reached the target yet.")

print("\nCalculation Completed!")
