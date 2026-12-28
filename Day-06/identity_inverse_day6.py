# ROBOT IDENTITY AND INVERSE MATRIX

# Original Matrix A
matrix_a = [
    [3, 1],
    [2, 1]
]

# 2x2 Identity Matrix
identity_matrix = [
    [1, 0],
    [0, 1]
]


# Function for Matrix Multiplication
def multiply_matrices(a, b):

    if len(a[0]) != len(b):
        raise ValueError("Matrix dimensions are not compatible")

    rows = len(a)
    columns = len(b[0])

    result = [
        [0.0 for j in range(columns)]
        for i in range(rows)
    ]

    for i in range(rows):
        for j in range(columns):
            for k in range(len(b)):
                result[i][j] += a[i][k] * b[k][j]

    return result


# Function to calculate 2x2 Matrix Inverse
def inverse_2x2(a):

    determinant = (
        a[0][0] * a[1][1]
        - a[0][1] * a[1][0]
    )

    if abs(determinant) < 1e-10:
        raise ValueError("Inverse does not exist: determinant is zero")

    inverse = [
        [a[1][1] / determinant, -a[0][1] / determinant],
        [-a[1][0] / determinant, a[0][0] / determinant]
    ]

    return determinant, inverse


# Calculate A multiplied by Identity
identity_result = multiply_matrices(
    matrix_a,
    identity_matrix
)

# Calculate Determinant and Inverse
determinant, inverse_matrix = inverse_2x2(matrix_a)

# Verify A multiplied by its Inverse
verification_result = multiply_matrices(
    matrix_a,
    inverse_matrix
)


# Display Results
print("ROBOT IDENTITY AND INVERSE MATRIX")

print("\nOriginal Matrix A:")
for row in matrix_a:
    print(row)

print("\nIdentity Matrix:")
for row in identity_matrix:
    print(row)

print("\nA multiplied by Identity:")
for row in identity_result:
    print([round(value, 2) for value in row])

print("\nDeterminant:", determinant)

print("\nInverse Matrix:")
for row in inverse_matrix:
    print([round(value, 2) for value in row])

print("\nA multiplied by its Inverse:")
for row in verification_result:
    print([round(value, 2) for value in row])

print("\nMatrix Inverse Verification Completed!")
