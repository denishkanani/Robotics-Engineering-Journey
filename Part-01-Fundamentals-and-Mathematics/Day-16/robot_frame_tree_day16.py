import numpy as np

def transform(rotation, translation):
    T = np.eye(4)
    T[:3, :3] = rotation
    T[:3, 3] = translation
    return T

def rotation_z(degrees):
    a = np.deg2rad(degrees)
    return np.array([
        [np.cos(a), -np.sin(a), 0.0],
        [np.sin(a),  np.cos(a), 0.0],
        [0.0, 0.0, 1.0]
    ])

I3 = np.eye(3)

# Frame tree: World -> Base -> Arm -> Tool
T_world_base = transform(rotation_z(90), [1.0, 0.0, 0.0])
T_base_arm = transform(I3, [0.0, 2.0, 0.0])
T_arm_tool = transform(I3, [0.0, 0.0, 3.0])

T_world_tool = T_world_base @ T_base_arm @ T_arm_tool

tool_origin = np.array([0.0, 0.0, 0.0, 1.0])
tool_x_point = np.array([1.0, 0.0, 0.0, 1.0])

origin_world = T_world_tool @ tool_origin
x_point_world = T_world_tool @ tool_x_point

print("ROBOT COORDINATE FRAME TREE")
print("World -> Base:\n", T_world_base)
print("Base -> Arm:\n", T_base_arm)
print("Arm -> Tool:\n", T_arm_tool)
print("Combined World -> Tool:\n", np.round(T_world_tool, 4))
print("Tool origin in world:", np.round(origin_world, 4))
print("Tool X point in world:", np.round(x_point_world, 4))

assert np.allclose(origin_world, [-1.0, 0.0, 3.0, 1.0])
assert np.allclose(x_point_world, [-1.0, 1.0, 3.0, 1.0])

print("All checks passed.")
