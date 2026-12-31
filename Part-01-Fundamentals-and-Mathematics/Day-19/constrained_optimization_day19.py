import numpy as np

# Minimize f(x) = (x - 5)^2 subject to 0 <= x <= 3.
def cost(x):
    return (x - 5.0)**2

def gradient(x):
    return 2.0 * (x - 5.0)

lower_bound = 0.0
upper_bound = 3.0
learning_rate = 0.1
x = 0.0

print("CONSTRAINED OPTIMIZATION")
print("Objective: minimize (x - 5)^2")
print("Constraint:", lower_bound, "<= x <=", upper_bound)
print("Unconstrained optimum: 5.0")

for step in range(1, 101):
    candidate = x - learning_rate * gradient(x)

    # Projection keeps the parameter inside the feasible range.
    x = np.clip(candidate, lower_bound, upper_bound)

    if step in [1, 2, 5, 10, 25, 100]:
        print(
            f"Iteration {step:3d}: "
            f"x={x:.6f}, cost={cost(x):.6f}"
        )

print("Constrained solution:", x)
print("Final cost:", cost(x))

assert lower_bound <= x <= upper_bound
assert np.isclose(x, upper_bound)
assert np.isclose(cost(x), 4.0)

print("All checks passed.")
