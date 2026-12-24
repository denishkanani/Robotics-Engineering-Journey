# Robot Decision Making - Day 3

# Simulated ultrasonic sensor readings
distances_cm = [10, 15, 20, 30, 50, 60]

# Check every sensor reading
for distance_cm in distances_cm:

    print("\n----------------------")
    print("Sensor Distance:", distance_cm, "cm")

    # Decision making
    if distance_cm <= 15:
        action = "STOP"

    elif distance_cm <= 30:
        action = "SLOW DOWN"

    else:
        action = "MOVE FORWARD"

    # Display robot decision
    print("Robot Action:", action)

print("\nRobot Decision Program Completed!")
