import math

print("ROBOT RIGHT TRIANGLE CALCULATOR")
print("--------------------------------")

# Robot movement
base = 8
height = 15

# Pythagorean theorem
hypotenuse = math.sqrt(base**2 + height**2)

# Total path travelled
total_distance = base + height

print(f"Base: {base} meters")
print(f"Height: {height} meters")

print(f"\nTotal Distance Travelled: {total_distance} meters")

print(f"Straight Line Displacement: {hypotenuse} meters")

print("\nCalculation Completed!")
