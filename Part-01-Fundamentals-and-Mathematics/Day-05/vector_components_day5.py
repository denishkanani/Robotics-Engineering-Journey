import math

# Vector configuration
magnitude = 20.0
angle_degrees = 60.0

# Convert degrees into radians
angle_radians = math.radians(angle_degrees)

# Calculate X and Y components
x_component = magnitude * math.cos(angle_radians)
y_component = magnitude * math.sin(angle_radians)

# Display results
print("ROBOT VECTOR COMPONENTS")

print("Vector Magnitude:", magnitude, "m")
print("Vector Direction:", angle_degrees, "degrees")

print("X Component:", round(x_component, 2), "m")
print("Y Component:", round(y_component, 2), "m")

# Reconstruct the original vector
calculated_magnitude = math.hypot(
    x_component,
    y_component
)

print(
    "Reconstructed Magnitude:",
    round(calculated_magnitude, 2),
    "m"
)

print("\nVector Components Calculation Completed!")
