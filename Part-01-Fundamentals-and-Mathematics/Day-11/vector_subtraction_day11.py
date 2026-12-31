def subtract(a, b):
    if len(a) != len(b) or len(a) not in (2,3):
        raise ValueError("Use matching 2D or 3D vectors")
    return tuple(x-y for x,y in zip(a,b))

if __name__ == "__main__":
    robot, target = (2,3), (7,7)
    relative = subtract(target, robot)
    print("Robot:", robot, "Target:", target)
    print("Target - Robot:", relative)
    print("3D:", subtract((5,6,7),(1,2,3)))
    assert relative == (5,4)
    assert subtract((5,6,7),(1,2,3)) == (4,4,4)
