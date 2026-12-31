
# DAY 1 - KALMAN FILTER
# Simple 1D stationary position estimation

# 1. Initial estimate
estimate = 10.0

# 2. Initial uncertainty
estimate_uncertainty = 4.0

# 3. Process noise
process_noise = 0.1

# 4. Sensor measurement noise
measurement_noise = 10.0

# 5. Simulated sensor measurements (cm)
measurements = [12.0, 11.5, 12.5, 12.0, 11.8]

print("KALMAN FILTER STARTED")

# 6. Process every sensor measurement
for measurement in measurements:

    # STEP A: PREDICTION
    predicted_estimate = estimate

    predicted_uncertainty = (
        estimate_uncertainty + process_noise
    )

    # STEP B: KALMAN GAIN
    kalman_gain = (
        predicted_uncertainty /
        (predicted_uncertainty + measurement_noise)
    )

    # STEP C: MEASUREMENT ERROR
    measurement_error = (
        measurement - predicted_estimate
    )

    # STEP D: UPDATE ESTIMATE
    estimate = (
        predicted_estimate +
        kalman_gain * measurement_error
    )

    # STEP E: UPDATE UNCERTAINTY
    estimate_uncertainty = (
        (1 - kalman_gain) * predicted_uncertainty
    )

    # DISPLAY RESULTS
    print("\nSensor Measurement:", measurement)

    print("Kalman Gain:", round(kalman_gain, 4))

    print("Updated Estimate:", round(estimate, 4))

    print(
        "Updated Uncertainty:",
        round(estimate_uncertainty, 4)
    )

print("\nFINAL ESTIMATED DISTANCE:", round(estimate, 4), "cm")
