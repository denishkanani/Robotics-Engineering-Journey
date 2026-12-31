import numpy as np

print("4x4 HOMOGENEOUS TRANSFORMATION")
print("--------------------------------")

# Original 3D point
point = np.array([1, 1, 2, 1])

# Rotation around Z-axis by 90 degrees
theta = np.radians(90)

c = np.cos(theta)
s = np.sin(theta)

# Combined Rotation + Translation Matrix
T = np.array([
    [c, -s, 0, 1],
    [s,  c, 0, 2],
    [0,  0, 1, 3],
    [0,  0, 0, 1]
])

# Apply transformation
new_point = T @ point

print("Original Point:", point)

print("\nTransformation Matrix:")
print(T)

print("\nNew Point:", np.round(new_point, 2))

print("\nTransformation Completed!")
