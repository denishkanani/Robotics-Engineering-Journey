import numpy as np

# Known true distances and corresponding noisy sensor readings.
true_distance = np.array([0., 1., 2., 3., 4., 5., 6., 7.])
sensor_reading = np.array([
    0.18, 1.13, 2.21, 3.14,
    4.22, 5.19, 6.29, 7.23
])

# Fit sensor_reading = slope * true_distance + intercept.
A = np.column_stack((
    true_distance,
    np.ones_like(true_distance)
))

parameters, residuals, rank, singular_values = np.linalg.lstsq(
    A, sensor_reading, rcond=None
)

slope, intercept = parameters

predicted_sensor = A @ parameters
residual_errors = sensor_reading - predicted_sensor

mse = np.mean(residual_errors ** 2)
rmse = np.sqrt(mse)

# Convert a new sensor reading back to calibrated distance.
new_sensor_reading = 4.20
calibrated_distance = (new_sensor_reading - intercept) / slope

print("ROBOT SENSOR CALIBRATION MINI PROJECT")
print("True distances:", true_distance)
print("Sensor readings:", sensor_reading)
print("Calibration slope:", slope)
print("Calibration intercept:", intercept)
print("Calibration equation: sensor = slope * distance + intercept")
print("Predicted readings:", np.round(predicted_sensor, 4))
print("Residual errors:", np.round(residual_errors, 4))
print("Calibration MSE:", mse)
print("Calibration RMSE:", rmse)
print("New sensor reading:", new_sensor_reading, "m")
print("Estimated calibrated distance:", calibrated_distance, "m")
print("Matrix rank:", rank)

assert rank == 2
assert 0.95 < slope < 1.05
assert 0.10 < intercept < 0.20
assert mse < 0.01
assert 3.9 < calibrated_distance < 4.1

print("All mini-project checks passed.")
