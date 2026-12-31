import math

# Two robot movement vectors
vector_a = (5.0, 3.0)
vector_b = (-2.0, 4.0)


# Function for Vector Addition
def add_vectors(a, b):

    x = a[0] + b[0]
    y = a[1] + b[1]

    return (x, y)


# Function for Vector Subtraction
def subtract_vectors(a, b):

    x = a[0] - b[0]
    y = a[1] - b[1]

    return (x, y)


# Function to calculate magnitude and direction
def vector_details(vector):

    x = vector[0]
    y = vector[1]

    magnitude = math.hypot(x, y)

    direction = math.degrees(
        math.atan2(y, x)
    )

    return magnitude, direction


# Calculate Addition
addition_result = add_vectors(vector_a, vector_b)

# Calculate Subtraction
subtraction_result = subtract_vectors(vector_a, vector_b)


print("ROBOT VECTOR ADDITION AND SUBTRACTION")

print("\nVector A:", vector_a)
print("Vector B:", vector_b)

print("\nVECTOR ADDITION")

print("Result:", addition_result)

magnitude, direction = vector_details(addition_result)

print("Magnitude:", round(magnitude, 2), "m")
print("Direction:", round(direction, 2), "degrees")


print("\nVECTOR SUBTRACTION")

print("Result:", subtraction_result)

magnitude, direction = vector_details(subtraction_result)

print("Magnitude:", round(magnitude, 2), "m")
print("Direction:", round(direction, 2), "degrees")


print("\nVector Calculation Completed!")
