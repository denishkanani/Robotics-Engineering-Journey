
print("ROBOT LINES AND PLANES CHECKER")
print("--------------------------------")

# 2D Line through two points
point_a = (1.0, 2.0)
point_b = (5.0, 6.0)


def line_equation(p1, p2):

    x1, y1 = p1
    x2, y2 = p2

    # General line equation: Ax + By + C = 0
    A = y1 - y2
    B = x2 - x1
    C = x1 * y2 - x2 * y1

    return A, B, C


def is_point_on_line(point, line, tolerance=1e-9):

    x, y = point
    A, B, C = line

    result = A * x + B * y + C

    return abs(result) < tolerance


line = line_equation(point_a, point_b)

print("\n2D LINE INFORMATION")
print("-------------------")
print(f"Point A: {point_a}")
print(f"Point B: {point_b}")
print(f"Line Equation: {line[0]:.0f}x + {line[1]:.0f}y + {line[2]:.0f} = 0")

test_points = [
    (1.0, 2.0),
    (3.0, 4.0),
    (2.0, 1.0)
]

print("\nPOINT-ON-LINE CHECK")
print("------------------")

for point in test_points:

    if is_point_on_line(point, line):
        print(f"{point}: ON the line")
    else:
        print(f"{point}: NOT on the line")


# 3D Plane checker
def is_point_on_plane(point, plane, tolerance=1e-9):

    x, y, z = point
    A, B, C, D = plane

    result = A*x + B*y + C*z + D

    return abs(result) < tolerance


print("\n3D PLANE INFORMATION")
print("--------------------")

# Ground plane: z = 0
ground_plane = (0, 0, 1, 0)

# Wall plane: x = 5
wall_plane = (1, 0, 0, -5)

drone = (2.0, 3.0, 5.0)
ground_point = (2.0, 3.0, 0.0)
wall_point = (5.0, 2.0, 3.0)

print(f"Ground Plane: z = 0")
print(f"Wall Plane: x = 5")

print("\nGROUND PLANE CHECK")

if is_point_on_plane(ground_point, ground_plane):
    print(f"{ground_point}: ON Ground")
else:
    print(f"{ground_point}: NOT on Ground")

if is_point_on_plane(drone, ground_plane):
    print(f"{drone}: ON Ground")
else:
    print(f"{drone}: ABOVE Ground")


print("\nWALL PLANE CHECK")

if is_point_on_plane(wall_point, wall_plane):
    print(f"{wall_point}: ON Wall")
else:
    print(f"{wall_point}: NOT on Wall")


print("\nGeometry Calculation Completed!")
