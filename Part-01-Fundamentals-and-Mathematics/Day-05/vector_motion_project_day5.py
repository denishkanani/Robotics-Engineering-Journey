import math


# Initial robot position
robot_x = 1.0
robot_y = 2.0

# Save initial position
start_x = robot_x
start_y = robot_y

# Total distance travelled
total_distance = 0.0


# Function: Add two vectors
def add_vectors(a, b):

    x = a[0] + b[0]
    y = a[1] + b[1]

    return (x, y)


# Function: Calculate vector magnitude
def calculate_magnitude(vector):

    return math.hypot(vector[0], vector[1])


# Function: Calculate vector direction
def calculate_direction(vector):

    angle = math.degrees(
        math.atan2(vector[1], vector[0])
    )

    return (angle + 360) % 360


# Robot movement commands
movements = [
    ("Move East", (2.0, -1.0)),
    ("Move North", (-3.0, 2.0)),
    ("Move West", (1.0, 3.0))
]


print("ROBOT VECTOR MOTION SIMULATOR")

print("Initial Position:", (robot_x, robot_y))

print("=" * 45)


# Execute robot movements
for movement_name, movement_vector in movements:

    # Calculate distance of this movement
    movement_distance = calculate_magnitude(
        movement_vector
    )

    # Add movement to total distance
    total_distance += movement_distance

    # Update robot position using vector addition
    current_position = (robot_x, robot_y)

    new_position = add_vectors(
        current_position,
        movement_vector
    )

    robot_x = new_position[0]
    robot_y = new_position[1]

    print("\nMovement:", movement_name)

    print("Movement Vector:", movement_vector)

    print("Movement Distance:", round(movement_distance, 2), "m")

    print("Updated Position:", (robot_x, robot_y))


# Calculate final displacement
displacement = (
    robot_x - start_x,
    robot_y - start_y
)

# Calculate final magnitude and direction
displacement_magnitude = calculate_magnitude(
    displacement
)

displacement_direction = calculate_direction(
    displacement
)


# Final results
print("\nFINAL ROBOT RESULTS")

print("Initial Position:", (start_x, start_y))

print("Final Position:", (robot_x, robot_y))

print("Total Distance:", round(total_distance, 2), "m")

print("Displacement:", displacement)

print(
    "Displacement Magnitude:",
    round(displacement_magnitude, 2),
    "m"
)

print(
    "Displacement Direction:",
    round(displacement_direction, 2),
    "degrees"
)

print("\nRobot Vector Motion Simulation Completed!")
