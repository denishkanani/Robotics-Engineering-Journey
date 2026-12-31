import math


# ROBOT CONFIGURATION
robot_x = 2.0
robot_y = 1.0
robot_heading = 90.0


# OBJECTS IN ROBOT FRAME
objects = [
    ("Front Object", (3.0, 0.0)),
    ("Left Object", (0.0, 2.0)),
    ("Rear Object", (-1.0, 0.0))
]


# MATRIX MULTIPLICATION FUNCTION
def multiply_matrices(a, b):

    if len(a[0]) != len(b):
        raise ValueError("Incompatible Matrix Dimensions")

    result = [
        [0.0 for j in range(len(b[0]))]
        for i in range(len(a))
    ]

    for i in range(len(a)):
        for j in range(len(b[0])):
            for k in range(len(b)):
                result[i][j] += a[i][k] * b[k][j]

    return result


# CREATE TRANSFORMATION MATRIX
def create_transform(x, y, angle_degrees):

    angle = math.radians(angle_degrees)

    c = math.cos(angle)
    s = math.sin(angle)

    return [
        [c, -s, x],
        [s, c, y],
        [0.0, 0.0, 1.0]
    ]


# CREATE INVERSE TRANSFORMATION
def create_inverse_transform(x, y, angle_degrees):

    angle = math.radians(angle_degrees)

    c = math.cos(angle)
    s = math.sin(angle)

    return [
        [c, s, -(c * x + s * y)],
        [-s, c, (s * x - c * y)],
        [0.0, 0.0, 1.0]
    ]


# TRANSFORM A POINT
def transform_point(matrix, point):

    point_matrix = [
        [point[0]],
        [point[1]],
        [1.0]
    ]

    result = multiply_matrices(matrix, point_matrix)

    return (
        result[0][0],
        result[1][0]
    )


# CREATE MATRICES
transform = create_transform(
    robot_x,
    robot_y,
    robot_heading
)

inverse_transform = create_inverse_transform(
    robot_x,
    robot_y,
    robot_heading
)


# IDENTITY MATRIX
identity_matrix = [
    [1.0, 0.0, 0.0],
    [0.0, 1.0, 0.0],
    [0.0, 0.0, 1.0]
]


# VERIFY TRANSFORM AND ITS INVERSE
verification = multiply_matrices(
    transform,
    inverse_transform
)


print("ROBOT COORDINATE TRANSFORMATION PROJECT")

print("\nRobot World Position:")
print("X:", robot_x, "m")
print("Y:", robot_y, "m")

print("Robot Heading:", robot_heading, "degrees")


print("\nTRANSFORMATION MATRIX")

for row in transform:
    print([round(value, 2) for value in row])


# PROCESS ALL OBJECTS
print("\nOBJECT COORDINATE TRANSFORMATIONS")

for name, robot_point in objects:

    world_point = transform_point(
        transform,
        robot_point
    )

    recovered_point = transform_point(
        inverse_transform,
        world_point
    )

    print("\nObject:", name)

    print("Robot Frame:", robot_point)

    print(
        "World Frame:",
        (
            round(world_point[0], 2),
            round(world_point[1], 2)
        )
    )

    print(
        "Back to Robot Frame:",
        (
            round(recovered_point[0], 2),
            round(recovered_point[1], 2)
        )
    )


# VERIFY IDENTITY
print("\nTRANSFORMATION INVERSE VERIFICATION")

for row in verification:
    print([round(value, 2) for value in row])


print("\nRobot Transformation Project Completed!")
