import numpy as np

# Two independent sensors measure the same distance.
# Their uncertainty levels are assumed known.
sensor_a_reading = 2.04
sensor_a_std = 0.10

sensor_b_reading = 1.96
sensor_b_std = 0.20

# Inverse-variance weights.
weight_a = 1.0 / (sensor_a_std ** 2)
weight_b = 1.0 / (sensor_b_std ** 2)

fused_reading = (
    weight_a * sensor_a_reading
    + weight_b * sensor_b_reading
) / (weight_a + weight_b)

# Fused variance for independent unbiased measurements.
fused_variance = 1.0 / (weight_a + weight_b)
fused_std = np.sqrt(fused_variance)

print("ROBOT SENSOR FUSION MINI PROJECT")
print("Sensor A reading:", sensor_a_reading, "m")
print("Sensor A std:", sensor_a_std, "m")
print("Sensor B reading:", sensor_b_reading, "m")
print("Sensor B std:", sensor_b_std, "m")
print("Sensor A weight:", weight_a)
print("Sensor B weight:", weight_b)
print("Sensor A normalized weight:", weight_a / (weight_a + weight_b))
print("Sensor B normalized weight:", weight_b / (weight_a + weight_b))
print("Fused distance:", fused_reading, "m")
print("Fused standard deviation:", fused_std, "m")

assert np.isclose(weight_a, 100.0)
assert np.isclose(weight_b, 25.0)
assert np.isclose(fused_reading, 2.024)
assert np.isclose(fused_variance, 0.008)
assert fused_std < sensor_a_std
assert fused_std < sensor_b_std

print("All mini-project checks passed.")
