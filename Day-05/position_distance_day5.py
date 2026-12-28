import math

# Initial robot position
start_x = 2.0
start_y = 1.0

# Current robot position
robot_x = start_x
robot_y = start_y

# Total distance travelled
total_distance = 0.0

# Robot movement: name, X movement, Y movement
movements = [
    ("Move East", 3.0, 0.0),
    ("Move North", 0.0, 4.0)
]

print("ROBOT POSITION AND DISPLACEMENT SIMULATOR")

print("Initial Position:", (start_x, start_y))

for movement_name, dx, dy in movements:

    # Distance covered in this movement
    segment_distance = math.hypot(dx, dy)

    # Update total distance
    total_distance += segment_distance

    # Update robot position
    robot_x += dx
    robot_y += dy

    print("\nMovement:", movement_name)
    print("Movement Distance:", round(segment_distance, 2), "m")
    print("Current Position:", (robot_x, robot_y))

# Calculate displacement
displacement_x = robot_x - start_x
displacement_y = robot_y - start_y

displacement_magnitude = math.hypot(
    displacement_x,
    displacement_y
)

direction = math.degrees(
    math.atan2(displacement_y, displacement_x)
)

print("\nFINAL RESULTS")

print("Initial Position:", (start_x, start_y))
print("Final Position:", (robot_x, robot_y))

print("Total Distance:", round(total_distance, 2), "m")

print(
    "Displacement:",
    (displacement_x, displacement_y)
)

print(
    "Displacement Magnitude:",
    round(displacement_magnitude, 2),
    "m"
)

print("Displacement Direction:", round(direction, 2), "degrees")

print("\nSimulation Completed!")
