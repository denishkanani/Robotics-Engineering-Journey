# Day 3 - Advanced Robot Decision Logic

# Different robot situations
scenarios = [
    {
        "name": "Clear Path",
        "distance_cm": 60,
        "person_detected": False,
        "emergency_stop": False
    },
    {
        "name": "Person Nearby",
        "distance_cm": 25,
        "person_detected": True,
        "emergency_stop": False
    },
    {
        "name": "Obstacle Very Near",
        "distance_cm": 10,
        "person_detected": False,
        "emergency_stop": False
    },
    {
        "name": "Person In Scene",
        "distance_cm": 60,
        "person_detected": True,
        "emergency_stop": False
    },
    {
        "name": "Emergency Situation",
        "distance_cm": 80,
        "person_detected": False,
        "emergency_stop": True
    }
]

# Check every situation
for scenario in scenarios:

    name = scenario["name"]
    distance_cm = scenario["distance_cm"]
    person_detected = scenario["person_detected"]
    emergency_stop = scenario["emergency_stop"]

    print("\n----------------------------")
    print("Situation:", name)
    print("Distance:", distance_cm, "cm")
    print("Person Detected:", person_detected)
    print("Emergency Stop:", emergency_stop)

    # Decision making
    if emergency_stop or distance_cm <= 15:

        action = "STOP"

    elif person_detected and distance_cm <= 30:

        action = "SLOW DOWN - PERSON NEARBY"

    elif not person_detected and distance_cm > 30:

        action = "MOVE FORWARD"

    else:

        action = "SLOW DOWN - CHECK SCENE"

    print("Robot Decision:", action)

print("\nAdvanced Decision System Completed!")
