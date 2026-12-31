# Day 3 - Autonomous Obstacle Avoiding Robot

# Robot settings
target_distance = 100.0
position = 0.0

kp = 0.4
track_width = 40.0

max_speed = 20.0
slow_speed = 8.0

tolerance = 2.0
dt = 1.0


# Decide the next robot state
def decide_next_state(
    current_state,
    front,
    left,
    right,
    start,
    emergency,
    turn_complete,
    reset
):

    # Emergency has highest priority
    if emergency:
        return "STOP"

    # Handle STOP state
    if current_state == "STOP":

        if reset:
            return "IDLE"

        return "STOP"

    # Handle IDLE state
    if current_state == "IDLE":

        if start:
            return "MOVE"

        return "IDLE"

    # Handle turning states
    if current_state in ("TURN_LEFT", "TURN_RIGHT"):

        if turn_complete:
            return "MOVE"

        return current_state

    # Obstacle avoidance
    if front <= 20:

        if left >= 30 and left > right:
            return "TURN_LEFT"

        elif right >= 30 and right > left:
            return "TURN_RIGHT"

        elif left >= 30 and right >= 30:
            return "TURN_LEFT"

        else:
            return "STOP"

    elif front <= 40:

        return "SLOW"

    return "MOVE"


# P Controller
def calculate_p_speed(error, max_allowed_speed):

    requested_speed = kp * error

    motor_speed = max(
        0.0,
        min(max_allowed_speed, requested_speed)
    )

    return requested_speed, motor_speed


# Sensor simulation scenarios
scenarios = [

    {
        "name": "Start Robot",
        "front": 100,
        "left": 60,
        "right": 60,
        "start": True
    },

    {
        "name": "Clear Path",
        "front": 90,
        "left": 60,
        "right": 60
    },

    {
        "name": "Medium Obstacle",
        "front": 35,
        "left": 50,
        "right": 45
    },

    {
        "name": "Obstacle - Left Clear",
        "front": 15,
        "left": 60,
        "right": 25
    },

    {
        "name": "Left Turn Completed",
        "front": 80,
        "left": 60,
        "right": 60,
        "turn_complete": True
    },

    {
        "name": "Obstacle - Right Clear",
        "front": 15,
        "left": 20,
        "right": 55
    },

    {
        "name": "Right Turn Completed",
        "front": 80,
        "left": 60,
        "right": 60,
        "turn_complete": True
    },

    {
        "name": "Emergency Situation",
        "front": 100,
        "left": 60,
        "right": 60,
        "emergency": True
    },

    {
        "name": "Reset After Emergency",
        "front": 100,
        "left": 60,
        "right": 60,
        "reset": True
    },

    {
        "name": "Restart Robot",
        "front": 100,
        "left": 60,
        "right": 60,
        "start": True
    },

    {
        "name": "Clear Path",
        "front": 100,
        "left": 60,
        "right": 60
    },

    {
        "name": "Clear Path",
        "front": 100,
        "left": 60,
        "right": 60
    },

    {
        "name": "Target Check",
        "front": 100,
        "left": 60,
        "right": 60
    }
]


# Initial FSM state
current_state = "IDLE"

print("AUTONOMOUS ROBOT SIMULATION STARTED")
print("Target Distance:", target_distance, "cm")


# Run every scenario
for cycle, scenario in enumerate(scenarios, start=1):

    print("\n================================")
    print("CYCLE:", cycle)
    print("Situation:", scenario["name"])

    front = scenario["front"]
    left = scenario["left"]
    right = scenario["right"]

    start = scenario.get("start", False)
    emergency = scenario.get("emergency", False)
    turn_complete = scenario.get("turn_complete", False)
    reset = scenario.get("reset", False)

    previous_state = current_state

    # Update FSM
    current_state = decide_next_state(
        current_state,
        front,
        left,
        right,
        start,
        emergency,
        turn_complete,
        reset
    )

    print("Front:", front, "cm")
    print("Left:", left, "cm")
    print("Right:", right, "cm")

    print("Previous State:", previous_state)
    print("Current State:", current_state)

    # Initialize wheel speeds
    left_speed = 0.0
    right_speed = 0.0

    # Apply P Controller during forward movement
    if current_state in ("MOVE", "SLOW"):

        error = target_distance - position

        print("Remaining Error:", round(error, 3), "cm")

        # Target reached
        if error <= tolerance:

            current_state = "STOP"

            print("TARGET REACHED!")
            print("Motor Command: STOP")

        else:

            if current_state == "MOVE":
                allowed_speed = max_speed
            else:
                allowed_speed = slow_speed

            requested, motor_speed = calculate_p_speed(
                error,
                allowed_speed
            )

            left_speed = motor_speed
            right_speed = motor_speed

            print("P Controller Output:", round(requested, 3))

    # Differential drive turning
    elif current_state == "TURN_LEFT":

        left_speed = 5.0
        right_speed = 15.0

    elif current_state == "TURN_RIGHT":

        left_speed = 15.0
        right_speed = 5.0

    # STOP and IDLE have zero motor speed
    else:

        print("Motor Command: STOP / IDLE")

    # Differential drive calculations
    linear_velocity = (
        left_speed + right_speed
    ) / 2

    angular_velocity = (
        right_speed - left_speed
    ) / track_width

    # Update simulated path distance
    position += linear_velocity * dt

    # Display motor and control information
    print("Left Wheel Speed:", round(left_speed, 3), "cm/s")
    print("Right Wheel Speed:", round(right_speed, 3), "cm/s")

    print("Linear Velocity:", round(linear_velocity, 3), "cm/s")
    print("Angular Velocity:", round(angular_velocity, 3), "rad/s")

    print("Robot State:", current_state)
    print("Travelled Distance:", round(position, 3), "cm")


print("\n================================")
print("AUTONOMOUS ROBOT SIMULATION COMPLETED")

print("Target:", target_distance, "cm")
print("Final Position:", round(position, 3), "cm")

final_error = target_distance - position

print("Final Error:", round(final_error, 3), "cm")
print("Final State:", current_state)
