import numpy as np

def position(t):
    return t ** 2

def velocity(t):
    return 2 * t

def acceleration(t):
    return 2.0

t0 = 1.0
t1 = 3.0
t = 2.0
h = 0.001

average_velocity = (position(t1) - position(t0)) / (t1 - t0)

# Central numerical derivative near t=2.
numerical_velocity = (
    position(t + h) - position(t - h)
) / (2 * h)

print("CALCULUS: RATES AND DERIVATIVES")
print("Position function: x(t) = t^2")
print("Average velocity from t=1 to t=3:", average_velocity, "m/s")
print("Analytical velocity at t=2:", velocity(t), "m/s")
print("Numerical velocity at t=2:", numerical_velocity, "m/s")
print("Acceleration:", acceleration(t), "m/s^2")

assert np.isclose(average_velocity, 4.0)
assert np.isclose(velocity(t), 4.0)
assert np.isclose(numerical_velocity, 4.0, atol=1e-5)
assert np.isclose(acceleration(t), 2.0)

print("All checks passed.")
