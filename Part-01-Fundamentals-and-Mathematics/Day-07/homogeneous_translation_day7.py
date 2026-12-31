import numpy as np

print("4x4 HOMOGENEOUS TRANSLATION")

# Original point in 3D
point = np.array([1, 2, 3, 1])

# 4x4 Translation Matrix
T = np.array([
    [1, 0, 0, 2],
    [0, 1, 0, 3],
    [0, 0, 1, 1],
    [0, 0, 0, 1]
])

# Apply transformation
new_point = T @ point

print("Original Point:", point)
print("Translation Matrix:")
print(T)

print("New Point:", new_point)
print("Homogeneous Translation Completed!")
