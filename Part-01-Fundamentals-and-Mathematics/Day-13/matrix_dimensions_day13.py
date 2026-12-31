import numpy as np

# Each row represents one robot position: [x, y]
positions = np.array([
    [2.0, 3.0],
    [4.0, 1.0],
    [6.0, 5.0]
])

rows, columns = positions.shape

print("MATRIX DIMENSIONS AND INDEXING")
print("Position matrix:\n", positions)
print("Rows:", rows)
print("Columns:", columns)
print("Shape:", positions.shape)
print("First position:", positions[0])
print("Value at row 1, column 0:", positions[1, 0])
print("All X coordinates:", positions[:, 0])
print("All Y coordinates:", positions[:, 1])

assert positions.shape == (3, 2)
assert rows == 3 and columns == 2
assert np.allclose(positions[0], [2.0, 3.0])
assert np.allclose(positions[:, 0], [2.0, 4.0, 6.0])

print("All checks passed.")
