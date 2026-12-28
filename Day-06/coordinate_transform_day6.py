import math

# Robot position in World Frame
robot_x = 2.0
robot_y = 1.0

# Robot heading in World Frame
robot_heading = 0

# Object position in Robot Frame
object_x = 3.0
object_y = 0.0


# Function to create transformation matrix
def create_transform(tx, ty, angle_degrees):

    angle = math.radians(angle_degrees)

    cosine = math.cos(angle)
    sine = math.sin(angle)

    transform = [
        [cosine, -sine, tx],
        [sine, cosine, ty],
        [0.0, 0.0, 1.0]
    ]

    return transform


# Function to transform a point
def transform_point(matrix, point):

    # Convert point into homogeneous coordinates
    point_h = [point[0], point[1], 1.0]

    result = [0.0, 0.0, 0.0]

    # Matrix multiplication
    for i in range(3):

        for j in range(3):

            result[i] += matrix[i][j] * point_h[j]

    return (result[0], result[1])


# Create transformation matrix
transformation = create_transform(
    robot_x,
    robot_y,
    robot_heading
)

# Object position in Robot Frame
object_robot = (object_x, object_y)

# Convert into World Frame
object_world = transform_point(
    transformation,
    object_robot
)


# Display Results
print("ROBOT COORDINATE TRANSFORMATION")

print("\nRobot World Position:")
print("X:", robot_x, "m")
print("Y:", robot_y, "m")

print("\nRobot Heading:", robot_heading, "degrees")

print("\nObject Position in Robot Frame:")
print(object_robot)

print("\nTransformation Matrix:")

for row in transformation:
    print([round(value, 2) for value in row])

print("\nObject Position in World Frame:")
print(
    (
        round(object_world[0], 2),
        round(object_world[1], 2)
    )
)

print("\nCoordinate Transformation Completed!")
