import numpy as np

angle = np.deg2rad(90)
tx, ty = 2.0, 1.0

T = np.array([
    [np.cos(angle), -np.sin(angle), tx],
    [np.sin(angle),  np.cos(angle), ty],
    [0.0,            0.0,           1.0]
])

point_robot = np.array([3.0, 0.0, 1.0])
point_world = T @ point_robot
point_recovered = np.linalg.inv(T) @ point_world

print("HOMOGENEOUS TRANSFORMATION")
print("Transformation matrix:\n", T)
print("Robot homogeneous point:", point_robot)
print("World homogeneous point:", point_world)
print("Recovered robot point:", point_recovered)

assert np.allclose(point_world, [2.0, 4.0, 1.0])
assert np.allclose(point_recovered, point_robot)

print("All checks passed.")
