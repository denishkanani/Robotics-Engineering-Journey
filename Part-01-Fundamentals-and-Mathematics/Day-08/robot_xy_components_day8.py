import math

print("ROBOT X-Y COMPONENT CALCULATOR")
print("--------------------------------")

# Each movement contains (distance, angle in degrees)
movements = [
    (6, 0),
    (6, 180)
]

# Initial robot position
total_x = 0.0
total_y = 0.0
total_distance = 0.0

# Process every movement
for index, (distance, angle_degree) in enumerate(movements, start=1):

    # Convert angle into radians
    angle_radian = math.radians(angle_degree)

    # Calculate X and Y components
    x_component = distance * math.cos(angle_radian)
    y_component = distance * math.sin(angle_radian)

    # Update robot position
    total_x += x_component
    total_y += y_component
    total_distance += distance

    print(f"\nMovement {index}: {distance} m at {angle_degree} degrees")
    print(f"X Component: {x_component:.3f} m")
    print(f"Y Component: {y_component:.3f} m")

# Calculate straight-line displacement
displacement = math.hypot(total_x, total_y)

print("\nFINAL ROBOT POSITION")
print("--------------------")
print(f"Total X Position: {total_x:.3f} m")
print(f"Total Y Position: {total_y:.3f} m")
print(f"Total Distance Travelled: {total_distance:.3f} m")
print(f"Straight Line Displacement: {displacement:.3f} m")

print("\nCalculation Completed!")
