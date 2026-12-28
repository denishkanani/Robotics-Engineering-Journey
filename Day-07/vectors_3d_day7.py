# 3D ROBOT VECTOR SIMULATOR

# Robot movement vector
movement_vector = [-3, 2, -1]

# Extract X, Y and Z components
x = movement_vector[0]
y = movement_vector[1]
z = movement_vector[2]


# Function to identify movement direction
def get_direction(value, positive, negative):

    if value > 0:
        return positive

    elif value < 0:
        return negative

    else:
        return "No Movement"


# Identify each direction
x_direction = get_direction(
    x, "Forward", "Backward"
)

y_direction = get_direction(
    y, "Left", "Right"
)

z_direction = get_direction(
    z, "Up", "Down"
)


# Display results
print("3D ROBOT VECTOR SIMULATOR")

print("\nMovement Vector:", movement_vector)

print("\nVector Components:")

print("X Component:", x, "m")
print("Y Component:", y, "m")
print("Z Component:", z, "m")

print("\nMovement Directions:")

print("X Direction:", x_direction)
print("Y Direction:", y_direction)
print("Z Direction:", z_direction)

print("\n3D Vector Simulation Completed!")
