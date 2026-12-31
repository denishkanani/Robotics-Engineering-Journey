
print("ROBOT ANGULAR WRAPAROUND SIMULATOR")
print("----------------------------------")


# Function 1: Normalize angle
def normalize_angle(angle):
    return angle % 360


# Function 2: Update robot heading
def update_heading(current_heading, turn_angle):

    new_heading = current_heading + turn_angle

    return normalize_angle(new_heading)


# Function 3: Calculate shortest angular error
def calculate_heading_error(current, target):

    error = (target - current + 180) % 360 - 180

    return error


# PART 1: Angle normalization

angles = [385, -120, 1080, -450, 540]

print("\nANGLE NORMALIZATION")
print("-------------------")

for angle in angles:

    normalized = normalize_angle(angle)

    print(
        f"Input: {angle:7.1f} degrees "
        f"-> Output: {normalized:6.1f} degrees"
    )


# PART 2: Robot turning

print("\nROBOT HEADING UPDATE")
print("--------------------")

turn_commands = [
    (355, 20),
    (5, -20),
    (180, 180)
]
for current, turn in turn_commands:

    new_heading = update_heading(current, turn)

    print(f"\nCurrent Heading: {current} degrees")
    print(f"Turn Command: {turn} degrees")
    print(f"New Heading: {new_heading} degrees")


# PART 3: Shortest direction to target

print("\nSHORTEST TURN CALCULATION")
print("-------------------------")

navigation_cases = [
    (355, 5),
    (5, 355),
    (270, 90),
    (45, 45)
]

for current, target in navigation_cases:

    error = calculate_heading_error(current, target)

    print(f"\nCurrent Heading: {current} degrees")
    print(f"Target Heading: {target} degrees")
    print(f"Heading Error: {error} degrees")

    if error > 0:
        print("Action: TURN LEFT")

    elif error < 0:
        print("Action: TURN RIGHT")

    else:
        print("Action: ALREADY FACING TARGET")


print("\nSimulation Completed!")
