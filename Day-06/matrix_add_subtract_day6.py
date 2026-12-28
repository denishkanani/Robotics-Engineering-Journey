# ROBOT MATRIX ADDITION AND SUBTRACTION

# Create Matrix A
matrix_a = [
    [1, 2],
    [3, 4]
]

# Create Matrix B
matrix_b = [
    [5, 6],
    [7, 8]
]


# Function for Matrix Addition
def add_matrices(a, b):

    result = []

    for i in range(len(a)):

        row = []

        for j in range(len(a[0])):

            value = a[i][j] + b[i][j]

            row.append(value)

        result.append(row)

    return result


# Function for Matrix Subtraction
def subtract_matrices(a, b):

    result = []

    for i in range(len(a)):

        row = []

        for j in range(len(a[0])):

            value = a[i][j] - b[i][j]

            row.append(value)

        result.append(row)

    return result


# Calculate Addition
addition_result = add_matrices(
    matrix_a,
    matrix_b
)

# Calculate Subtraction
subtraction_result = subtract_matrices(
    matrix_a,
    matrix_b
)


# Display Results
print("ROBOT MATRIX OPERATIONS")

print("\nMatrix A:")
for row in matrix_a:
    print(row)

print("\nMatrix B:")
for row in matrix_b:
    print(row)

print("\nMATRIX ADDITION:")
for row in addition_result:
    print(row)

print("\nMATRIX SUBTRACTION:")
for row in subtraction_result:
    print(row)


# Robot Position Correction Example
robot_position = [
    [2],
    [3]
]

position_correction = [
    [1],
    [-1]
]

corrected_position = add_matrices(
    robot_position,
    position_correction
)

print("\nROBOT POSITION CORRECTION")

print("Old X:", robot_position[0][0])
print("Old Y:", robot_position[1][0])

print("New X:", corrected_position[0][0])
print("New Y:", corrected_position[1][0])

print("\nMatrix Operations Completed!")
