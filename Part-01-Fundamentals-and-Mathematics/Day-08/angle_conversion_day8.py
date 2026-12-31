import math

print("ROBOTICS ANGLE CONVERSION")
print("-------------------------")

# Angles in degrees
angles = [15, 60, 120, 225, 315]

for degree in angles:

    # Convert degrees into radians
    radian = math.radians(degree)

    print(
        f"Degree: {degree:3}° "
        f"-> Radian: {radian:.3f}"
    )

print("\nAngle Conversion Completed!")
