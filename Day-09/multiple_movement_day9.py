
import math

print("MULTIPLE MOVEMENT ROBOT SIMULATOR")
print("---------------------------------")

# Initial robot pose
x = 0.0
y = 0.0
heading = 0.0

total_distance = 0.0

# Robot movement commands
commands = [
    ("MOVE", 3),
    ("TURN", 90),
    ("MOVE", 4),
    ("TURN", 90),
    ("MOVE", 3),
    ("TURN", -90),
    ("MOVE", 2)
]

# Execute commands
for step, (action, value) in enumerate(commands, start=1):

    print(f"\nStep {step}: {action} {value}")

    if action == "MOVE":

        angle = math.radians(heading)

        dx = value * math.cos(angle)
        dy = value * math.sin(angle)

        x += dx
        y += dy

        total_distance += abs(value)

        print(f"X Movement: {dx:.3f} m")
        print(f"Y Movement: {dy:.3f} m")

    elif action == "TURN":

        heading = (heading + value) % 360

        print(f"New Heading: {heading:.3f} degrees")

    print(f"Current X: {x:.3f} m")
    print(f"Current Y: {y:.3f} m")
    print(f"Current Heading: {heading:.3f} degrees")


# Calculate final displacement
displacement = math.hypot(x, y)

print("\nFINAL ROBOT POSE")
print("----------------")
print(f"X Position: {x:.3f} m")
print(f"Y Position: {y:.3f} m")
print(f"Heading: {heading:.3f} degrees")

print(f"Total Distance: {total_distance:.3f} m")
print(f"Displacement: {displacement:.3f} m")

print("\nSimulation Completed!")
