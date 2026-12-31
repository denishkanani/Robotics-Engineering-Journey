import numpy as np

# Three unit basis vectors of a 3D coordinate frame.
x_axis = np.array([1.0, 0.0, 0.0])
y_axis = np.array([0.0, 1.0, 0.0])
z_axis = np.array([0.0, 0.0, 1.0])

point = np.array([1.0, 2.0, 3.0])

print("3D COORDINATE FRAME")
print("X axis:", x_axis)
print("Y axis:", y_axis)
print("Z axis:", z_axis)
print("3D point [x, y, z]:", point)
print("Point magnitude:", np.linalg.norm(point))
print("Frame matrix:\n", np.column_stack((x_axis, y_axis, z_axis)))

assert np.allclose(np.linalg.norm(x_axis), 1.0)
assert np.allclose(np.linalg.norm(y_axis), 1.0)
assert np.allclose(np.linalg.norm(z_axis), 1.0)
assert np.allclose(np.linalg.norm(point), np.sqrt(14))
assert np.allclose(
    np.column_stack((x_axis, y_axis, z_axis)),
    np.eye(3)
)

print("All checks passed.")
