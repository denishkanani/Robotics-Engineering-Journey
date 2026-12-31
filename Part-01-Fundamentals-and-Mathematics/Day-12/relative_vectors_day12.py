import math

def subtract(a, b):
    if len(a) != len(b) or len(a) not in (2, 3):
        raise ValueError("Use matching 2D or 3D points.")
    return tuple(x-y for x,y in zip(a,b))

def magnitude(v):
    return math.sqrt(sum(x*x for x in v))

def main():
    robot = (2, 3)
    target = (7, 7)
    obstacle = (5, 4)

    target_relative = subtract(target, robot)
    obstacle_relative = subtract(obstacle, robot)

    print("Robot:", robot)
    print("Target:", target)
    print("Target relative vector:", target_relative)
    print("Target distance:", round(magnitude(target_relative), 3))

    print("\nObstacle:", obstacle)
    print("Obstacle relative vector:", obstacle_relative)
    print("Obstacle distance:", round(magnitude(obstacle_relative), 3))

    assert target_relative == (5, 4)
    assert obstacle_relative == (3, 1)
    assert math.isclose(magnitude(target_relative), math.sqrt(41))
    assert math.isclose(magnitude(obstacle_relative), math.sqrt(10))

if __name__ == "__main__":
    main()
