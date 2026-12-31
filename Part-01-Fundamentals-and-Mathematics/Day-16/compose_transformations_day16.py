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

T_world_base = np.eye(4)
T_world_base[:3, :3] = rotation_z(90)
T_world_base[:3, 3] = [1.0, 0.0, 0.0]

T_base_tool = np.eye(4)
T_base_tool[:3, :3] = rotation_x(90)
T_base_tool[:3, 3] = [0.0, 2.0, 0.0]

# Tool coordinates are transformed into world coordinates.
T_world_tool = T_world_base @ T_base_tool

point_tool = np.array([0.0, 0.0, 1.0, 1.0])

# Apply each transformation step by step.
point_base = T_base_tool @ point_tool
point_world_sequential = T_world_base @ point_base

# Apply the combined transformation.
point_world_composed = T_world_tool @ point_tool

print("TRANSFORMATION COMPOSITION")
print("World to base transform:\n", T_world_base)
print("Base to tool transform:\n", T_base_tool)
print("Combined world-tool transform:\n", np.round(T_world_tool, 4))
print("Tool point:", point_tool)
print("Point in base frame:", np.round(point_base, 4))
print("World point, step by step:", np.round(point_world_sequential, 4))
print("World point, composed:", np.round(point_world_composed, 4))

assert np.allclose(point_world_sequential, point_world_composed)
assert np.allclose(point_world_composed, [0.0, 0.0, 0.0, 1.0])

print("All checks passed.")
