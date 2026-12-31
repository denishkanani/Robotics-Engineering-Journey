# Day 3 - Obstacle Avoidance System

# Different robot situations
scenarios = [

    {
        "name": "Clear Path",
        "front": 80,
        "left": 50,
        "right": 45,
        "emergency": False
    },

    {
        "name": "Front Obstacle - Left Clear",
        "front": 15,
        "left": 60,
        "right": 25,
        "emergency": False
    },

    {
        "name": "Front Obstacle - Right Clear",
        "front": 10,
        "left": 20,
        "right": 55,
        "emergency": False
    },

    {
        "name": "Both Sides Blocked",
        "front": 10,
        "left": 18,
        "right": 22,
        "emergency": False
    },

    {
        "name": "Emergency Situation",
        "front": 80,
        "left": 60,
        "right": 50,
        "emergency": True
    },

    {
        "name": "Medium Distance",
        "front": 30,
        "left": 50,
        "right": 45,
        "emergency": False
    }
]


# Check every situation
for scenario in scenarios:

    name = scenario["name"]

    front_distance = scenario["front"]
    left_distance = scenario["left"]
    right_distance = scenario["right"]

    emergency_stop = scenario["emergency"]

    print("\n----------------------------")
    print("Situation:", name)

    print("Front:", front_distance, "cm")
    print("Left:", left_distance, "cm")
    print("Right:", right_distance, "cm")

    # Robot decision logic

    if emergency_stop:

        action = "STOP - EMERGENCY"

    elif front_distance > 40:

        action = "MOVE FORWARD"

    elif front_distance > 20:

        action = "SLOW DOWN"

    elif left_distance >= 30 and left_distance > right_distance:

        action = "TURN LEFT"

    elif right_distance >= 30 and right_distance > left_distance:

        action = "TURN RIGHT"

    elif left_distance >= 30 and right_distance >= 30:

        action = "TURN LEFT - EQUAL CLEARANCE"

    else:

        action = "STOP - NO SAFE PATH"

    print("Robot Action:", action)


print("\nObstacle Avoidance System Completed!")
