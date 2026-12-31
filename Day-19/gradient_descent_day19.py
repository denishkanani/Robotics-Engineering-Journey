import numpy as np

def cost(w):
    return (w - 3.0)**2

def gradient(w):
    return 2.0 * (w - 3.0)

w = -4.0
learning_rate = 0.1
iterations = 50

initial_cost = cost(w)

print("GRADIENT DESCENT")
print("Initial parameter:", w)
print("Initial cost:", initial_cost)
print("Learning rate:", learning_rate)

for step in range(1, iterations + 1):
    grad = gradient(w)
    w = w - learning_rate * grad

    if step in [1, 2, 5, 10, 20, 50]:
        print(
            f"Iteration {step:2d}: "
            f"w={w:.6f}, cost={cost(w):.8f}"
        )

final_cost = cost(w)

print("Final parameter:", w)
print("Final cost:", final_cost)

assert abs(w - 3.0) < 1e-3
assert final_cost < initial_cost
assert final_cost < 1e-6

print("All checks passed.")
