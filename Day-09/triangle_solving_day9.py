
import math

print("ROBOT TRIANGLE SOLVER")
print("---------------------")

# CASE 1: Known X and Y, find distance and angle

target_dx = 20.0
target_dy = 60.0

distance = math.hypot(target_dx, target_dy)

heading = math.degrees(
    math.atan2(target_dy, target_dx)
) % 360

print("\nCASE 1: FIND DISTANCE AND ANGLE")
print("--------------------------------")
print(f"X Side: {target_dx:.3f} m")
print(f"Y Side: {target_dy:.3f} m")
print(f"Direct Distance: {distance:.3f} m")
print(f"Robot Heading: {heading:.3f} degrees")

# CASE 2: Known distance and heading, find X and Y

travel_distance = 13.0
heading_degrees = 30.0

angle_radians = math.radians(heading_degrees)

x_side = travel_distance * math.cos(angle_radians)
y_side = travel_distance * math.sin(angle_radians)

# Verify the triangle
check_distance = math.hypot(x_side, y_side)

print("\nCASE 2: FIND X AND Y SIDES")
print("--------------------------")
print(f"Travel Distance: {travel_distance:.3f} m")
print(f"Heading: {heading_degrees:.3f} degrees")
print(f"X Side: {x_side:.3f} m")
print(f"Y Side: {y_side:.3f} m")
print(f"Verified Distance: {check_distance:.3f} m")

print("\nTriangle Calculation Completed!")
