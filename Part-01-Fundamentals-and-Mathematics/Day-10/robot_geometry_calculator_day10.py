import math


def calculate_robot_geometry(robot, target):

    # 1. Coordinate differences
    dx = target[0] - robot[0]
    dy = target[1] - robot[1]
    dz = target[2] - robot[2]

    # 2. 2D horizontal distance
    distance_2d = math.hypot(dx, dy)

    # 3. Complete 3D distance
    distance_3d = math.sqrt(dx**2 + dy**2 + dz**2)

    # 4. Mathematical direction
    direction = math.degrees(math.atan2(dy, dx)) % 360

    # 5. Compass bearing
    bearing = (90 - direction) % 360

    # 6. Midpoint
    midpoint = (
        (robot[0] + target[0]) / 2,
        (robot[1] + target[1]) / 2,
        (robot[2] + target[2]) / 2
    )

    # 7. Slope
    if dx == 0:
        slope = "Undefined (Vertical Line)"
    else:
        slope = dy / dx

    print("\nROBOT-TO-TARGET GEOMETRY")
    print("------------------------")

    print("Robot Position:", robot)
    print("Target Position:", target)

    print("\nCOORDINATE DIFFERENCE")
    print("dx:", dx)
    print("dy:", dy)
    print("dz:", dz)

    print("\nDISTANCE")
    print("2D Horizontal Distance:", round(distance_2d, 3))
    print("3D Distance:", round(distance_3d, 3))

    print("\nDIRECTION")
    print("Mathematical Direction:", round(direction, 3))
    print("Compass Bearing:", round(bearing, 3))

    print("\nMIDPOINT")
    print("Midpoint:", midpoint)

    print("\nSLOPE")
    print("Slope:", slope)


# Original practical
robot_position = (2, 3, 1)
target_position = (7, 7, 4)

calculate_robot_geometry(robot_position, target_position)

print("\n" + "=" * 40)

# Challenge practical
robot_position = (1, 2, 0)
target_position = (4, 6, 3)

calculate_robot_geometry(robot_position, target_position)
