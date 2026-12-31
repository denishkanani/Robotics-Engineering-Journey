import math

print("ROBOT HEADING AND MOVEMENT SIMULATOR")
print("------------------------------------")

# Initial robot pose
x = 0.0
y = 0.0
heading = 0.0

total_distance = 0.0

# Robot commands
commands = [
    ("TURN", 90),
    ("MOVE", 6),
    ("TURN", 90),
    ("MOVE", 2)
]

def clean(value):
    # Remove very small floating-point errors
    if abs(value) < 1e-10:
        return 0.0
    return value

# Execute robot commands
for index, (action, value) in enumerate(commands, start=1):

    print(f"\nStep {index}: {action} {value}")

    if action == "MOVE":

        # Convert heading into radians
        heading_radian = math.radians(heading)

        # Calculate movement
        dx = value * math.cos(heading_radian)
        dy = value * math.sin(heading_radian)

        # Update position
        x = clean(x + dx)
        y = clean(y + dy)

        # Total travelled distance
        total_distance += abs(value)

        print(f"Movement X: {dx:.3f} m")
        print(f"Movement Y: {dy:.3f} m")

    elif action == "TURN":

        # Update robot heading
        heading = (heading + value) % 360

        print(f"New Heading: {heading:.3f} degrees")

# Calculate displacement from initial position
displacement = math.hypot(x, y)

print("\nFINAL ROBOT POSE")
print("----------------")
print(f"X Position: {x:.3f} m")
print(f"Y Position: {y:.3f} m")
print(f"Heading: {heading:.3f} degrees")
print(f"Total Distance: {total_distance:.3f} m")
print(f"Displacement: {displacement:.3f} m")

# Target position
target_x = 10
target_y = 8

# Calculate target direction
dx_target = target_x - x
dy_target = target_y - y

target_distance = math.hypot(dx_target, dy_target)

print("\nTARGET NAVIGATION")
print("-----------------")

print(f"Target X: {target_x} m")
print(f"Target Y: {target_y} m")
print(f"Distance to Target: {target_distance:.3f} m")

if target_distance == 0:
    print("Robot has reached the target!")
else:

    target_angle = math.degrees(
        math.atan2(dy_target, dx_target)
    ) % 360

    # Calculate shortest signed heading error
    heading_error = (
        target_angle - heading + 180
    ) % 360 - 180

    print(f"Target Direction: {target_angle:.3f} degrees")
    print(f"Heading Error: {heading_error:.3f} degrees")

    if heading_error > 0:
        print("Robot needs to turn LEFT.")
    elif heading_error < 0:
        print("Robot needs to turn RIGHT.")
    else:
        print("Robot is already facing the target.")

print("\nSimulation Completed!")
