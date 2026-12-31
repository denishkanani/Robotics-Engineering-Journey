
# DAY 1 - SENSOR FUSION

# Simulated ultrasonic readings (cm)
ultrasonic = [52, 51, 53, 50, 54]

# Simulated LiDAR readings (cm)
lidar = [49, 50, 51, 49, 50]

# Sensor weights
ultrasonic_weight = 0.7
lidar_weight = 0.3

# Store combined measurements
fused_readings = []

# Combine corresponding sensor readings
for ultra, laser in zip(ultrasonic, lidar):

    fused_distance = (
        ultra * ultrasonic_weight
        + laser * lidar_weight
    )

    fused_readings.append(round(fused_distance, 2))

# Display results
print("Ultrasonic:", ultrasonic)
print("LiDAR:", lidar)
print("Fused Readings:", fused_readings)
