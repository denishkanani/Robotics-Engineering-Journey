import math

# Original 3D point
point = [1.0, 2.0, 3.0]


# X Axis Rotation - Roll
def rotation_x(angle_degrees):

    angle = math.radians(angle_degrees)

    c = math.cos(angle)
    s = math.sin(angle)

    return [
        [1.0, 0.0, 0.0],
        [0.0, c, -s],
        [0.0, s, c]
    ]


# Y Axis Rotation - Pitch
def rotation_y(angle_degrees):

    angle = math.radians(angle_degrees)

    c = math.cos(angle)
    s = math.sin(angle)

    return [
        [c, 0.0, s],
        [0.0, 1.0, 0.0],
        [-s, 0.0, c]
    ]


# Z Axis Rotation - Yaw
def rotation_z(angle_degrees):

    angle = math.radians(angle_degrees)

    c = math.cos(angle)
    s = math.sin(angle)

    return [
        [c, -s, 0.0],
        [s, c, 0.0],
        [0.0, 0.0, 1.0]
    ]


# Multiply 3x3 Matrix with 3D Point
def rotate_point(matrix, point):

    result = [0.0, 0.0, 0.0]

    for i in range(3):

        for j in range(3):

            result[i] += matrix[i][j] * point[j]

    return result


# Rotation scenarios
scenarios = [
    ("X Axis - Roll", rotation_x(45)),
    ("Y Axis - Pitch", rotation_y(45)),
    ("Z Axis - Yaw", rotation_z(45))
]


print("3D ROBOT ROTATION SIMULATOR")

print("Original Point:", point)

for name, matrix in scenarios:

    rotated_point = rotate_point(matrix, point)

    print("\nRotation:", name)

    print("Rotated Point:", [
        round(value, 2) for value in rotated_point
    ])


print("\n3D Rotation Simulation Completed!")
