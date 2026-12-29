
import math

print("COMPLETE ROBOT MOTION CALCULATOR")
print("--------------------------------")

# Initial robot position
x = 0.0
y = 0.0

total_distance = 0.0

# Movement commands:
# (Travel Distance, Compass Bearing)

movements = [
    (6.0, 90.0),
    (4.0, 0.0),
    (6.0, 270.0),
    (4.0, 180.0),
    (8.0, 45.0)
]

# Normalize bearing between 0 and 360
def normalize_bearing(bearing):
    return bearing % 360


# Convert compass bearing to mathematical heading
def compass_to_math_heading(bearing):

    return (90 - bearing) % 360


# Clean very small floating-point errors
def clean(value):

    if abs(value) < 1e-10:
        return 0.0

    return value


# Execute each movement
for step, (distance, bearing) in enumerate(movements, start=1):

    if distance < 0:
        raise ValueError("Travel distance cannot be negative.")

    bearing = normalize_bearing(bearing)

    # Convert bearing into mathematical heading
    heading = compass_to_math_heading(bearing)

    # Convert degrees into radians
    angle = math.radians(heading)

    # Calculate X and Y displacement
    dx = distance * math.cos(angle)
    dy = distance * math.sin(angle)

    # Update robot position
    x = clean(x + dx)
    y = clean(y + dy)

    # Update total travelled distance
    total_distance += distance

    print(f"\nStep {step}")
    print(f"Travel Distance: {distance:.3f} m")
    print(f"Compass Bearing: {bearing:.3f} degrees")
    print(f"X Movement: {clean(dx):.3f} m")
    print(f"Y Movement: {clean(dy):.3f} m")
    print(f"Current X: {x:.3f} m")
    print(f"Current Y: {y:.3f} m")


# Calculate final displacement
displacement = math.hypot(x, y)

print("\nFINAL ROBOT STATUS")
print("------------------")

print(f"Final X Position: {x:.3f} m")
print(f"Final Y Position: {y:.3f} m")
print(f"Total Distance: {total_distance:.3f} m")
print(f"Displacement: {displacement:.3f} m")


# Calculate final direction
if displacement < 1e-9:

    print("Final Direction: Undefined (at starting position)")
    print("Final Bearing: Undefined")

else:

    math_direction = math.degrees(
        math.atan2(y, x)
    ) % 360

    final_bearing = (90 - math_direction) % 360

    print(f"Math Direction: {math_direction:.3f} degrees")
    print(f"Final Compass Bearing: {final_bearing:.3f} degrees")


print("\nRobot Motion Calculation Completed!")
