# ROBOT MATRIX MULTIPLICATION


# Matrix A
matrix_a = [
    [2, 1],
    [0, 3]
]

# Matrix B
matrix_b = [
    [4, 2],
    [1, 5]
]


# Function for Matrix Multiplication
def multiply_matrices(a, b):

    # Check whether multiplication is possible
    if len(a[0]) != len(b):
        raise ValueError("Matrix dimensions are not compatible")

    # Create empty result matrix
    rows = len(a)
    columns = len(b[0])

    result = [
        [0 for j in range(columns)]
        for i in range(rows)
    ]

    # Matrix multiplication
    for i in range(rows):

        for j in range(columns):

            for k in range(len(b)):

                result[i][j] += a[i][k] * b[k][j]

    return result


# Calculate multiplication
result = multiply_matrices(matrix_a, matrix_b)


# Display matrices
print("ROBOT MATRIX MULTIPLICATION")

print("\nMatrix A:")
for row in matrix_a:
    print(row)

print("\nMatrix B:")
for row in matrix_b:
    print(row)

print("\nMULTIPLICATION RESULT:")
for row in result:
    print(row)

print("\nMatrix Multiplication Completed!")
