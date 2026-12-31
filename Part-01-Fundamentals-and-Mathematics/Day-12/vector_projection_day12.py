import math

def dot(a, b):
    if len(a) != len(b) or len(a) not in (2, 3):
        raise ValueError("Use matching 2D or 3D vectors.")
    return sum(x*y for x,y in zip(a,b))

def project_vector(a, b):
    denominator = dot(b, b)
    if denominator == 0:
        raise ValueError("Cannot project onto a zero vector.")
    scale = dot(a, b) / denominator
    return tuple(scale*x for x in b)

def scalar_projection(a, b):
    length = math.sqrt(dot(b, b))
    if length == 0:
        raise ValueError("Cannot project onto a zero vector.")
    return dot(a, b) / length

if __name__ == "__main__":
    a = (4, 3)
    direction_x = (1, 0)
    direction_y = (0, 2)

    print("Vector A:", a)
    print("Projection onto X:", project_vector(a, direction_x))
    print("Scalar component along X:", scalar_projection(a, direction_x))
    print("Projection onto Y:", project_vector(a, direction_y))

    challenge = project_vector((3, 4), (1, 1))
    print("Challenge projection:", challenge)

    assert project_vector(a, direction_x) == (4.0, 0.0)
    assert project_vector(a, direction_y) == (0.0, 3.0)
    assert math.isclose(scalar_projection(a, direction_x), 4)
    assert all(math.isclose(x,y) for x,y in zip(challenge,(3.5,3.5)))
