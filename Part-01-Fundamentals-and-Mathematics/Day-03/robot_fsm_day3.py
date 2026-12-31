# Day 3 - Finite State Machine (FSM)

# Function to update robot state
def update_robot_state(
    current_state,
    front_distance,
    left_distance,
    right_distance,
    start_command,
    emergency_stop,
    turn_complete,
    reset_command
):

    # Emergency has the highest priority
    if emergency_stop:
        return "STOP"

    # Handle STOP state
    if current_state == "STOP":

        if reset_command:
            return "IDLE"

        return "STOP"

    # Handle IDLE state
    if current_state == "IDLE":

        if start_command:
            return "MOVE"

        return "IDLE"

    # Handle turning states
    if current_state in ("TURN_LEFT", "TURN_RIGHT"):

        if turn_complete:
            return "MOVE"

        return current_state

    # Obstacle avoidance decisions
    if front_distance <= 20:

        if left_distance >= 30 and left_distance > right_distance:
            return "TURN_LEFT"

        elif right_distance >= 30 and right_distance > left_distance:
            return "TURN_RIGHT"

        elif left_distance >= 30 and right_distance >= 30:
            return "TURN_LEFT"

        else:
            return "STOP"

    elif front_distance <= 40:

        return "SLOW"

    else:

        return "MOVE"


# Different situations for testing
scenarios = [

    {
        "name": "Waiting for Start",
        "front": 100,
        "left": 70,
        "right": 70,
        "start": False,
        "emergency": False,
        "turn_complete": False,
        "reset": False
    },

    {
        "name": "Start Robot",
        "front": 100,
        "left": 70,
        "right": 70,
        "start": True,
        "emergency": False,
        "turn_complete": False,
        "reset": False
    },

    {
        "name": "Medium Obstacle",
        "front": 35,
        "left": 60,
        "right": 45,
        "start": False,
        "emergency": False,
        "turn_complete": False,
        "reset": False
    },

    {
        "name": "Near Obstacle - Left Clear",
        "front": 15,
        "left": 60,
        "right": 25,
        "start": False,
        "emergency": False,
        "turn_complete": False,
        "reset": False
    },

    {
        "name": "Turning Completed",
        "front": 80,
        "left": 60,
        "right": 60,
        "start": False,
        "emergency": False,
        "turn_complete": True,
        "reset": False
    },

    {
        "name": "Emergency Situation",
        "front": 80,
        "left": 60,
        "right": 60,
        "start": False,
        "emergency": True,
        "turn_complete": False,
        "reset": False
    },

    {
        "name": "Reset After Emergency",
        "front": 80,
        "left": 60,
        "right": 60,
        "start": False,
        "emergency": False,
        "turn_complete": False,
        "reset": True
    }
]


# Initial robot state
current_state = "IDLE"


# Process every scenario
for scenario in scenarios:

    print("\n----------------------------")
    print("Situation:", scenario["name"])

    previous_state = current_state

    current_state = update_robot_state(
        current_state=current_state,
        front_distance=scenario["front"],
        left_distance=scenario["left"],
        right_distance=scenario["right"],
        start_command=scenario["start"],
        emergency_stop=scenario["emergency"],
        turn_complete=scenario["turn_complete"],
        reset_command=scenario["reset"]
    )

    print("Previous State:", previous_state)
    print("New State:", current_state)

    if previous_state != current_state:
        print("State Transition:", previous_state, "->", current_state)
    else:
        print("State Unchanged:", current_state)


print("\nRobot FSM Simulation Completed!")
