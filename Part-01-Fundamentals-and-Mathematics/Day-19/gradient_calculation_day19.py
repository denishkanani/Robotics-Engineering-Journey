import numpy as np

def cost(w, b):
    return (w - 2.0)**2 + (b + 1.0)**2

w = 5.0
b = 1.0
h = 1e-5

# Analytical partial derivatives.
gradient_w = 2.0 * (w - 2.0)
gradient_b = 2.0 * (b + 1.0)

# Central finite differences.
numeric_w = (
    cost(w + h, b) - cost(w - h, b)
) / (2 * h)

numeric_b = (
    cost(w, b + h) - cost(w, b - h)
) / (2 * h)

print("GRADIENT CALCULATION")
print("Parameter w:", w)
print("Parameter b:", b)
print("Cost:", cost(w, b))
print("Analytical gradient:", [gradient_w, gradient_b])
print("Numerical gradient:", [numeric_w, numeric_b])

assert np.allclose([gradient_w, gradient_b], [6.0, 4.0])
assert np.allclose(
    [numeric_w, numeric_b],
    [gradient_w, gradient_b],
    atol=1e-6
)

print("All checks passed.")
