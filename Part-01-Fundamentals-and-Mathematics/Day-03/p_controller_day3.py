# Day 3 - Proportional Controller

# Target position in centimeters
target_position = 100.0

# Initial robot position
measured_position = 0.0

# Proportional gain
kp = 0.4

# Time step in seconds
dt = 1.0

# Maximum motor speed
max_speed = 20.0

# Acceptable target error
tolerance = 1.0

# Maximum control cycles
max_cycles = 30

reached_target = False

print("PROPORTIONAL CONTROLLER STARTED")

print("Target Position:", target_position, "cm")
print("Initial Position:", measured_position, "cm")
print("Kp:", kp)

# Feedback control loop
for cycle in range(1, max_cycles + 1):

    # Calculate current error
    error = target_position - measured_position

    print("\n----------------------------")
    print("Cycle:", cycle)
    print("Current Position:", round(measured_position, 3), "cm")
    print("Error:", round(error, 3), "cm")

    # Check whether target has been reached
    if abs(error) <= tolerance:

        print("Motor Command: STOP")
        print("Target Reached!")

        reached_target = True
        break

    # Proportional control calculation
    requested_speed = kp * error

    # Apply maximum speed limit
    motor_speed = max(
        -max_speed,
        min(max_speed, requested_speed)
    )

    # Determine movement direction
    if motor_speed > 0:
        action = "MOVE FORWARD"

    else:
        action = "MOVE BACKWARD"

    # Simulate robot movement
    measured_position += motor_speed * dt

    print("P Controller Output:", round(requested_speed, 3))
    print("Motor Speed:", round(motor_speed, 3), "cm/s")
    print("Robot Action:", action)
    print("New Position:", round(measured_position, 3), "cm")


if not reached_target:
    print("\nTarget not reached within maximum cycles")

print("\nP Controller Simulation Completed!")
