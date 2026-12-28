import math

# Scalar quantities
travel_distance = 7.0
robot_speed = 0.5

# Vector displacement
displacement_x = 3.0
displacement_y = 4.0

# Calculate displacement magnitude
displacement = math.hypot(
    displacement_x,
    displacement_y
)

# Calculate displacement direction
direction = math.degrees(
    math.atan2(displacement_y, displacement_x)
)

# Robot velocity vector
speed = 0.4
heading_degrees = 30.0

heading_radians = math.radians(heading_degrees)

velocity_x = speed * math.cos(heading_radians)
velocity_y = speed * math.sin(heading_radians)

print("ROBOT VECTOR SIMULATION")

print("Travel Distance:", travel_distance, "m")
print("Robot Speed:", robot_speed, "m/s")

print("Displacement X:", displacement_x, "m")
print("Displacement Y:", displacement_y, "m")

print("Displacement Magnitude:", round(displacement, 2), "m")
print("Displacement Direction:", round(direction, 2), "degrees")

print("Velocity X:", round(velocity_x, 4), "m/s")
print("Velocity Y:", round(velocity_y, 4), "m/s")

print("Robot Vector Simulation Completed!")
