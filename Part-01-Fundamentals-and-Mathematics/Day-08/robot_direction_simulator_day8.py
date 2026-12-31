
import math

print("AUTONOMOUS ROBOT DIRECTION SIMULATOR")
print("------------------------------------")

# Initial robot position and heading
x = 0.0
y = 0.0
heading = 0.0

total_distance = 0.0

# Robot movement commands
commands = [
    ("MOVE", 8),
    ("TURN", 90),
    ("MOVE", 6),
    ("TURN", -90),
    ("MOVE", 4)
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

        print(f"Movement X: {dx:.3f} m")
        print(f"Movement Y: {dy:.3f} m")

    elif action == "TURN":

        heading = (heading + value) % 360

        print(f"New Heading: {heading:.3f} degrees")

    print(f"Current X: {x:.3f} m")
    print(f"Current Y: {y:.3f} m")
    print(f"Current Heading: {heading:.3f} degrees")

# Final robot information
displacement = math.hypot(x, y)

print("\nFINAL ROBOT STATUS")
print("------------------")
print(f"X Position: {x:.3f} m")
print(f"Y Position: {y:.3f} m")
print(f"Heading: {heading:.3f} degrees")
print(f"Total Distance: {total_distance:.3f} m")
print(f"Displacement: {displacement:.3f} m")

# Target navigation
target_x = 12.0
target_y = 10.0

dx_target = target_x - x
dy_target = target_y - y

target_distance = math.hypot(dx_target, dy_target)

print("\nTARGET NAVIGATION")
print("-----------------")
print(f"Target X: {target_x:.3f} m")
print(f"Target Y: {target_y:.3f} m")
print(f"Distance to Target: {target_distance:.3f} m")

if target_distance < 1e-9:

    print("Robot has reached the target!")

else:

    target_angle = math.degrees(
        math.atan2(dy_target, dx_target)
    ) % 360

    heading_error = (
        target_angle - heading + 180
    ) % 360 - 180

    print(f"Target Direction: {target_angle:.3f} degrees")
    print(f"Heading Error: {heading_error:.3f} degrees")

    if heading_error > 0:
        print("Action: TURN LEFT")

    elif heading_error < 0:
        print("Action: TURN RIGHT")

    else:
        print("Action: MOVE FORWARD")

print("\nSimulation Completed!")
