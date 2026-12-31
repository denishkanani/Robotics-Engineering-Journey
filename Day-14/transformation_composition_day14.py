import numpy as np

angle = np.deg2rad(90)

T_translation = np.array([
    [1.0, 0.0,  2.0],
    [0.0, 1.0,  1.0],
    [0.0, 0.0,  1.0]
])

T_rotation = np.array([
    [np.cos(angle), -np.sin(angle), 0.0],
    [np.sin(angle),  np.cos(angle), 0.0],
    [0.0,            0.0,           1.0]
])

point = np.array([3.0, 0.0, 1.0])

# First rotate the point, then translate it.
T_combined = T_translation @ T_rotation
result_rotate_then_translate = T_combined @ point

# Reverse order: translate first, then rotate.
T_reversed = T_rotation @ T_translation
result_translate_then_rotate = T_reversed @ point

print("TRANSFORMATION COMPOSITION")
print("Original point:", point)
print("Rotate then translate:", result_rotate_then_translate)
print("Translate then rotate:", result_translate_then_rotate)
print("Combined transformation:\n", T_combined)

assert np.allclose(result_rotate_then_translate, [2.0, 4.0, 1.0])
assert np.allclose(result_translate_then_rotate, [-1.0, 5.0, 1.0])
assert not np.allclose(
    result_rotate_then_translate,
    result_translate_then_rotate
)

print("All checks passed.")
