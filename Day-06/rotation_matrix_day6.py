import math

# Original robot position
robot_position = [2.0, 1.0]


# Function to create a 2D Rotation Matrix
def create_rotation_matrix(angle_degrees):

    # Convert degrees into radians
    angle = math.radians(angle_degrees)

    # Calculate cosine and sine
    cosine = math.cos(angle)
    sine = math.sin(angle)

    # Create rotation matrix
    rotation_matrix = [
        [cosine, -sine],
        [sine, cosine]
    ]

    return rotation_matrix


# Function to multiply Rotation Matrix with Position
def rotate_point(rotation_matrix, point):

    result = [0.0, 0.0]

    for i in range(2):

        for j in range(2):

            result[i] += (
                rotation_matrix[i][j] * point[j]
            )

    return result


# Rotation scenarios
angles = [45, -90]


print("ROBOT 2D ROTATION SIMULATOR")

print("Original Robot Position:", robot_position)

for angle in angles:

    # Create rotation matrix
    rotation_matrix = create_rotation_matrix(angle)

    # Calculate rotated position
    new_position = rotate_point(
        rotation_matrix,
        robot_position
    )

    print("\nRotation Angle:", angle, "degrees")

    print("Rotation Matrix:")

    for row in rotation_matrix:
        print([round(value, 2) for value in row])

    print(
        "New Robot Position:",
        [round(value, 2) for value in new_position]
    )


print("\nRobot Rotation Simulation Completed!")
