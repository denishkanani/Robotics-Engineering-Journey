import math

print("ROBOT TRIGONOMETRY CALCULATOR")
print("--------------------------------")

# Robot movement distance
distance = 10

# Robot movement angle in degrees
angle_degree = 45

# Convert degree into radians
angle_radian = math.radians(angle_degree)

# Calculate Sin, Cos and Tan
sin_value = math.sin(angle_radian)
cos_value = math.cos(angle_radian)
tan_value = math.tan(angle_radian)

# Calculate robot movement components
x_movement = distance * cos_value
y_movement = distance * sin_value

print(f"Movement Distance: {distance} meters")
print(f"Movement Angle: {angle_degree} degrees")

print("\nTRIGONOMETRY VALUES")
print(f"Sin: {sin_value:.3f}")
print(f"Cos: {cos_value:.3f}")
print(f"Tan: {tan_value:.3f}")

print("\nROBOT MOVEMENT")
print(f"Forward Movement (X): {x_movement:.3f} meters")
print(f"Left Movement (Y): {y_movement:.3f} meters")

print("\nCalculation Completed!")
