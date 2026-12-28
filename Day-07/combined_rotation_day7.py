import math

# Original 3D point
point = [1.0, 2.0, 3.0]


# Create X Rotation Matrix
def rotation_x(angle):
    a = math.radians(angle)
    c = math.cos(a)
    s = math.sin(a)

    return [
        [1, 0, 0],
        [0, c, -s],
        [0, s, c]
    ]


# Create Y Rotation Matrix
def rotation_y(angle):
    a = math.radians(angle)
    c = math.cos(a)
    s = math.sin(a)

    return [
        [c, 0, s],
        [0, 1, 0],
        [-s, 0, c]
    ]


# Create Z Rotation Matrix
def rotation_z(angle):
    a = math.radians(angle)
    c = math.cos(a)
    s = math.sin(a)

    return [
        [c, -s, 0],
        [s, c, 0],
        [0, 0, 1]
    ]


# Multiply two 3x3 matrices
def multiply_matrices(a, b):

    result = [
        [0.0 for j in range(3)]
        for i in range(3)
    ]

    for i in range(3):
        for j in range(3):
            for k in range(3):
                result[i][j] += a[i][k] * b[k][j]

    return result


# Multiply matrix with 3D point
def multiply_point(matrix, point):

    result = [0.0, 0.0, 0.0]

    for i in range(3):
        for j in range(3):
            result[i] += matrix[i][j] * point[j]

    return result


# Rotation angles
roll = 90
pitch = 0
yaw = 90

# Create rotation matrices
Rx = rotation_x(roll)
Ry = rotation_y(pitch)
Rz = rotation_z(yaw)


# Apply rotations one by one
after_roll = multiply_point(Rx, point)

after_pitch = multiply_point(Ry, after_roll)

after_yaw = multiply_point(Rz, after_pitch)


# Combine all rotation matrices
combined_matrix = multiply_matrices(
    Rz,
    multiply_matrices(Ry, Rx)
)

# Apply combined matrix directly
combined_result = multiply_point(
    combined_matrix,
    point
)


# Display results
print("3D COMBINED ROTATION SIMULATOR")

print("Original Point:", point)

print("\nAfter Roll X:", [
    round(v, 2) for v in after_roll
])

print("After Pitch Y:", [
    round(v, 2) for v in after_pitch
])

print("After Yaw Z:", [
    round(v, 2) for v in after_yaw
])

print("\nCombined Rotation Result:", [
    round(v, 2) for v in combined_result
])

print("\nCombined Rotation Simulation Completed!")
