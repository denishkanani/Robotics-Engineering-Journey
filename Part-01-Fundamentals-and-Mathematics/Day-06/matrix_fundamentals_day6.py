# ROBOT MATRIX FUNDAMENTALS

# Create a 2x3 matrix
matrix = [
    [1, 2, 3],
    [4, 5, 6]
]

print("ROBOT MATRIX FUNDAMENTALS")

# Display the complete matrix
print("\nMatrix:")
for row in matrix:
    print(row)

# Calculate matrix dimensions
rows = len(matrix)
columns = len(matrix[0])

print("\nMatrix Information")

print("Number of Rows:", rows)
print("Number of Columns:", columns)
print("Matrix Size:", rows, "x", columns)

# Access individual matrix elements
print("\nMatrix Elements")

print("First Row, First Column:", matrix[0][0])
print("First Row, Second Column:", matrix[0][1])
print("Second Row, First Column:", matrix[1][0])
print("Second Row, Third Column:", matrix[1][2])

# Robot position as a column matrix
robot_position = [
    [2.0],
    [3.0]
]

print("\nROBOT POSITION MATRIX")

print("X Position:", robot_position[0][0], "m")
print("Y Position:", robot_position[1][0], "m")

print("\nMatrix Simulation Completed!")
