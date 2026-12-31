import math

# Function to calculate vector magnitude
def calculate_magnitude(x, y):

    magnitude = math.hypot(x, y)

    return magnitude

# Function to calculate vector direction
def calculate_direction(x, y):

    angle_radians = math.atan2(y, x)

    angle_degrees = math.degrees(angle_radians)

    return angle_degrees

# Robot movement scenarios
vectors = [
    ("North East", 3, 4),
    ("South East", 4, -2),
    ("North West", -3, 4),
    ("South West", -3, -4)
]

print("ROBOT VECTOR MAGNITUDE AND DIRECTION")

for name, x, y in vectors:

    magnitude = calculate_magnitude(x, y)

    direction = calculate_direction(x, y)

    # Convert negative angle into 0 to 360 range
    direction_360 = (direction + 360) % 360

    print("\nMovement:", name)

    print("X Component:", x, "m")
    print("Y Component:", y, "m")

    print("Magnitude:", round(magnitude, 2), "m")

    print("Direction:", round(direction, 2), "degrees")

    print(
        "Direction (0-360):",
        round(direction_360, 2),
        "degrees"
    )

print("\nVector Analysis Completed!")
