import math

# 3D Robot Movement Vectors
vectors = [
    ("Custom Robot Movement", (4.0, 4.0, 7.0)),
    ("Backward and Down", (-3.0, 2.0, -1.0)),
    ("Vertical Movement", (0.0, 0.0, 5.0))
]


# Function to calculate 3D Vector Magnitude
def calculate_magnitude(vector):

    x = vector[0]
    y = vector[1]
    z = vector[2]

    magnitude = math.sqrt(
        x**2 + y**2 + z**2
    )

    return magnitude


# Display results
print("3D ROBOT VECTOR MAGNITUDE")

for name, vector in vectors:

    magnitude = calculate_magnitude(vector)

    print("\nMovement:", name)

    print("X:", vector[0], "m")
    print("Y:", vector[1], "m")
    print("Z:", vector[2], "m")

    print("3D Magnitude:", round(magnitude, 2), "m")


print("\n3D Vector Magnitude Calculation Completed!")
