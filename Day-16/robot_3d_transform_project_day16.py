import numpy as np

def rotation_x(degrees):
    a = np.deg2rad(degrees)
    return np.array([
        [1.0, 0.0, 0.0],
        [0.0, np.cos(a), -np.sin(a)],
        [0.0, np.sin(a),  np.cos(a)]
    ])

def rotation_z(degrees):
    a = np.deg2rad(degrees)
    return np.array([
        [np.cos(a), -np.sin(a), 0.0],
        [np.sin(a),  np.cos(a), 0.0],
        [0.0, 0.0, 1.0]
    ])

def make_transform(R, t):
    T = np.eye(4)
    T[:3, :3] = R
    T[:3, 3] = t
    return T

# Robot base pose in the world.
T_world_base = make_transform(rotation_z(45), [2.0, 1.0, 0.0])

# Camera pose relative to the robot base.
T_base_camera = make_transform(rotation_x(30), [0.2, 0.0, 0.5])

# Transform camera coordinates directly into world coordinates.
T_world_camera = T_world_base @ T_base_camera

# Three observed points, stored as columns.
points_camera = np.array([
    [1.0, 0.0, 0.0],
    [0.0, 1.0, 0.0],
    [0.0, 0.0, 1.0],
    [1.0, 1.0, 1.0]
])

points_world = T_world_camera @ points_camera

# Recover the original camera-frame observations.
points_camera_recovered = np.linalg.inv(T_world_camera) @ points_world

print("3D ROBOT TRANSFORMATION MINI PROJECT")
print("World -> Base:\n", np.round(T_world_base, 4))
print("Base -> Camera:\n", np.round(T_base_camera, 4))
print("World -> Camera:\n", np.round(T_world_camera, 4))
print("Camera points:\n", points_camera)
print("Points in world frame:\n", np.round(points_world, 4))
print("Recovered camera points:\n", np.round(points_camera_recovered, 4))

assert T_world_camera.shape == (4, 4)
assert np.allclose(T_world_camera[3], [0, 0, 0, 1])
assert np.allclose(points_camera_recovered, points_camera)
assert np.allclose(
    T_world_camera,
    T_world_base @ T_base_camera
)

print("All mini-project checks passed.")
