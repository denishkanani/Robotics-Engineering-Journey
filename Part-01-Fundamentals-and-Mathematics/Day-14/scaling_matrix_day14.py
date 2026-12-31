import numpy as np

S = np.array([
    [2.0, 0.0],
    [0.0, 0.5]
])

point = np.array([3.0, 4.0])
scaled_point = S @ point
recovered_point = np.linalg.inv(S) @ scaled_point

print("SCALING MATRIX")
print("Scaling matrix:\n", S)
print("Original point:", point)
print("Scaled point:", scaled_point)
print("Recovered point:", recovered_point)

assert np.allclose(scaled_point, [6.0, 2.0])
assert np.allclose(recovered_point, point)

print("All checks passed.")
