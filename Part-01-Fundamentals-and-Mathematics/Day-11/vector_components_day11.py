import math

# Robot movement
magnitude = 12
angle_degrees = 60

# Convert degrees to radians
angle_radians = math.radians(angle_degrees)

# Calculate vector components
x = magnitude * math.cos(angle_radians)
y = magnitude * math.sin(angle_radians)

print("ROBOT VECTOR COMPONENTS")
print("-----------------------")

print("Magnitude:", magnitude)
print("Angle:", angle_degrees)

print("X Component:", round(x, 3))
print("Y Component:", round(y, 3))

print("\nVector:", (round(x, 3), round(y, 3)))
