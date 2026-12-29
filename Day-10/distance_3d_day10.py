
import math

print("ROBOT 3D DISTANCE CALCULATOR")
print("----------------------------")

drone = (1.0, 2.0, 3.0)
target = (4.0, 6.0, 8.0)

# Calculate coordinate differences
dx = target[0] - drone[0]
dy = target[1] - drone[1]
dz = target[2] - drone[2]

# Horizontal distance (X and Y only)
horizontal_distance = math.hypot(dx, dy)

# Complete 3D distance
distance_3d = math.sqrt(
    dx**2 + dy**2 + dz**2
)

print("\nDRONE INFORMATION")
print("-----------------")
print(f"Drone Position: {drone}")
print(f"Target Position: {target}")

print("\nCOORDINATE DIFFERENCES")
print("----------------------")
print(f"X Difference: {dx:.3f} m")
print(f"Y Difference: {dy:.3f} m")
print(f"Z Difference: {dz:.3f} m")

print("\nDISTANCE RESULTS")
print("----------------")
print(f"Horizontal Distance: {horizontal_distance:.3f} m")
print(f"3D Direct Distance: {distance_3d:.3f} m")

if distance_3d < 0.001:
    print("\nDrone has reached the destination!")
else:
    print("\nDrone has not reached the destination yet.")

print("\n3D Calculation Completed!")
