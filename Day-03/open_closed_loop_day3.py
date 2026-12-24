# Day 3 - Open-loop vs Closed-loop Control

print("OPEN-LOOP CONTROL")

# Target distance
target_distance = 100

# Fixed motor command
commanded_speed = 20

# Motor running time
run_time = 5

# Expected distance
expected_distance = commanded_speed * run_time

# Simulated actual speed due to load
actual_speed = 16

# Actual distance
actual_distance = actual_speed * run_time

# Error after movement
error = target_distance - actual_distance

print("Target Distance:", target_distance, "cm")
print("Commanded Speed:", commanded_speed, "cm/s")
print("Running Time:", run_time, "seconds")
print("Expected Distance:", expected_distance, "cm")
print("Actual Distance:", actual_distance, "cm")
print("Final Error:", error, "cm")

print("\nOPEN-LOOP MOVEMENT COMPLETED")


# ==================================

print("\nCLOSED-LOOP CONTROL")

# Target distance
target_distance = 100

# Initial measured position from encoder
measured_position = 0

print("Target Distance:", target_distance, "cm")

# Feedback control cycles
reached_target = False

for cycle in range(1, 21):

    # Read feedback and calculate error
    error = target_distance - measured_position

    print("\nCycle:", cycle)
    print("Encoder Position:", measured_position, "cm")
    print("Remaining Error:", error, "cm")

    # Stop when target is reached
    if error <= 2:

        print("Motor Command: STOP")
        print("Target Reached!")
        reached_target = True
        break

    # Move fast when far from target
    elif error > 20:

        motor_command = "MOVE FAST"
        movement = 20

    # Move slowly near target
    else:

        motor_command = "MOVE SLOW"
        movement = min(5, error)

    print("Motor Command:", motor_command)

    # Simulate robot movement and encoder feedback
    measured_position += movement

    print("New Encoder Position:", measured_position, "cm")


if not reached_target:
    print("Target was not reached")

print("\nClosed-loop Control Completed!")
