
# DAY 1 - SENSOR CALIBRATION AND FILTERING

# Raw sensor measurements
raw_readings = [52, 51, 53, 50, 54, 55, 56]

# Known sensor offset
calibration_offset = 3

# Correct sensor readings
corrected_readings = []

for reading in raw_readings:
    corrected = reading - calibration_offset
    corrected_readings.append(corrected)

print("Raw Readings:", raw_readings)

print("Calibrated Readings:", corrected_readings)


# Moving average filter
window_size = 2

filtered_readings = []

for i in range(len(corrected_readings) - window_size + 1):

    window = corrected_readings[i:i + window_size]

    average = sum(window) / window_size

    filtered_readings.append(round(average, 2))

print("Filtered Readings:", filtered_readings)
