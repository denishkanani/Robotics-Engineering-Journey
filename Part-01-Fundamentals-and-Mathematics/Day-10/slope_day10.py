
import math

print("ROBOT SLOPE CALCULATOR")
print("---------------------")

# Starting and ending points
point_a = (3.0, 2.0)
point_b = (3.0, 8.0)

# Calculate coordinate changes
dx = point_b[0] - point_a[0]
dy = point_b[1] - point_a[1]

# Calculate distance
distance = math.hypot(dx, dy)

print("\nPOINT INFORMATION")
print("-----------------")
print(f"Point A: {point_a}")
print(f"Point B: {point_b}")

print("\nCOORDINATE CHANGES")
print("------------------")
print(f"X Change: {dx:.3f} m")
print(f"Y Change: {dy:.3f} m")
print(f"Line Distance: {distance:.3f} m")

print("\nSLOPE ANALYSIS")
print("--------------")

if abs(dx) < 1e-9:

    print("Slope: Undefined (Vertical Line)")

else:

    slope = dy / dx

    print(f"Slope: {slope:.3f}")

    if slope > 0:
        print("Line Type: Positive Slope")

    elif slope < 0:
        print("Line Type: Negative Slope")

    else:
        print("Line Type: Horizontal")

# Calculate line direction
if distance < 1e-9:

    print("Direction: Undefined (Both points are same)")

else:

    direction = math.degrees(
        math.atan2(dy, dx)
    ) % 360

    print(f"Line Direction: {direction:.3f} degrees")

print("\nSlope Calculation Completed!")
