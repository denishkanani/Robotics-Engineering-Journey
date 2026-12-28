import math

print("ROBOT DIRECTION CALCULATOR")
print("---------------------------")

# Robot movement vectors (X, Y)
directions = [
    ("Straight Left", 0, 5),
    ("Straight Backward", -5, 0),
    ("Straight Right", 0, -5)

]

for name, dx, dy in directions:

    print(f"\n{name}")

    # Calculate distance
    distance = math.hypot(dx, dy)

    print(f"X: {dx}")
    print(f"Y: {dy}")
    print(f"Distance: {distance:.3f} m")

    # Direction is undefined if there is no movement
    if distance == 0:
        print("Direction: Undefined (No Movement)")
        continue

    # Calculate direction using atan2
    angle_radian = math.atan2(dy, dx)

    # Convert radians into degrees
    angle_degree = math.degrees(angle_radian)

    # Convert into 0 to 360 degree format
    angle_360 = angle_degree % 360

    print(f"Direction Angle: {angle_degree:.3f} degrees")
    print(f"Direction (0-360): {angle_360:.3f} degrees")

print("\nCalculation Completed!")
