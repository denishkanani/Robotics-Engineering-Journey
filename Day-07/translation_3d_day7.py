# 3D ROBOT TRANSLATION SIMULATOR

# Initial robot position
robot_position = [3, 2, 1]

# Robot movement commands
movements = [
    ("Move Forward", (2.0, 0.0, 0.0)),
    ("Move Left", (0.0, 1.0, 0.0)),
    ("Move Up", (0.0, 0.0, 1.0)),
    ("Move Backward and Down", (-1.0, 0.0, -0.5))
]


# Function to translate robot position
def translate_position(position, movement):

    new_position = []

    for i in range(3):

        new_value = position[i] + movement[i]

        new_position.append(new_value)

    return new_position


print("3D ROBOT TRANSLATION SIMULATOR")

print("Initial Position:", robot_position)

print("=" * 45)


# Execute movements
for name, movement in movements:

    robot_position = translate_position(
        robot_position,
        movement
    )

    print("\nMovement:", name)

    print("Translation Vector:", movement)

    print("Updated Robot Position:", robot_position)


print("\nFINAL ROBOT POSITION")

print("X:", robot_position[0], "m")
print("Y:", robot_position[1], "m")
print("Z:", robot_position[2], "m")

print("\n3D Translation Simulation Completed!")
