import math

def subtract(a, b):
    return tuple(x-y for x,y in zip(a,b))

def magnitude(v):
    return math.sqrt(sum(x*x for x in v))

def normalize(v):
    length = magnitude(v)
    if length == 0:
        raise ValueError("Zero vector has no direction.")
    return tuple(x/length for x in v)

def dot(a, b):
    return sum(x*y for x,y in zip(a,b))

def project(a, direction):
    denominator = dot(direction, direction)
    if denominator == 0:
        raise ValueError("Direction cannot be zero.")
    scale = dot(a, direction) / denominator
    return tuple(scale*x for x in direction)

def main():
    robot = (2, 2)
    target = (8, 6)
    obstacle = (5, 3)

    to_target = subtract(target, robot)
    to_obstacle = subtract(obstacle, robot)
    target_direction = normalize(to_target)

    velocity = (2, 0)
    forward_component = project(velocity, target_direction)

    print("ROBOT NAVIGATION VECTOR SIMULATOR")
    print("---------------------------------")
    print("Robot position:", robot)
    print("Target position:", target)
    print("Obstacle position:", obstacle)

    print("\nTARGET")
    print("Relative vector:", to_target)
    print("Distance:", round(magnitude(to_target), 3))
    print("Unit direction:", tuple(round(x, 3) for x in target_direction))

    print("\nOBSTACLE")
    print("Relative vector:", to_obstacle)
    print("Distance:", round(magnitude(to_obstacle), 3))

    print("\nVELOCITY PROJECTION")
    print("Robot velocity:", velocity)
    print("Velocity along target direction:",
          tuple(round(x, 3) for x in forward_component))

    assert to_target == (6, 4)
    assert to_obstacle == (3, 1)
    assert math.isclose(magnitude(to_target), math.sqrt(52))
    assert math.isclose(magnitude(to_obstacle), math.sqrt(10))
    assert math.isclose(magnitude(target_direction), 1)
    assert all(math.isclose(x,y) for x,y in zip(
        forward_component, (1.3846153846, 0.9230769231)
    ))

if __name__ == "__main__":
    main()
