
import math

print("ROBOT BEARING CALCULATOR")
print("------------------------")

# Robot position
robot_x = 1.0
robot_y = 2.0

# Target position
target_x = 4.0
target_y = 6.0

# Calculate relative position
dx = target_x - robot_x
dy = target_y - robot_y

# Calculate distance
distance = math.hypot(dx, dy)

# Mathematical angle from +X axis
math_angle = math.degrees(
    math.atan2(dy, dx)
) % 360

# Compass bearing from North clockwise
compass_bearing = (90 - math_angle) % 360

print(f"Robot Position: ({robot_x}, {robot_y})")
print(f"Target Position: ({target_x}, {target_y})")

print("\nDIRECTION RESULTS")
print("-----------------")
print(f"X Difference: {dx:.3f} m")
print(f"Y Difference: {dy:.3f} m")
print(f"Distance: {distance:.3f} m")
print(f"Math Direction: {math_angle:.3f} degrees")
print(f"Compass Bearing: {compass_bearing:.3f} degrees")

print("\nCalculation Completed!")
