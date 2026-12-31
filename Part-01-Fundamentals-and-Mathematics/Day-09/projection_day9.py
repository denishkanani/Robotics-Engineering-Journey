
import math

print("ROBOT DISTANCE PROJECTION")
print("-------------------------")

# Robot movement
travel_distance = 12.0
heading_degrees = 120.0

# Convert degrees to radians
heading_radians = math.radians(heading_degrees)

# Calculate X and Y projections
x_movement = travel_distance * math.cos(heading_radians)
y_movement = travel_distance * math.sin(heading_radians)

# Calculate displacement from components
displacement = math.hypot(x_movement, y_movement)

print(f"\nTravel Distance: {travel_distance:.3f} m")
print(f"Heading: {heading_degrees:.3f} degrees")

print("\nMOVEMENT COMPONENTS")
print("-------------------")
print(f"X Movement: {x_movement:.3f} m")
print(f"Y Movement: {y_movement:.3f} m")
print(f"Displacement: {displacement:.3f} m")

print("\nCalculation Completed!")
