import math

def magnitude(v):
    return math.sqrt(sum(x*x for x in v))

def normalize(v):
    if len(v) not in (2, 3):
        raise ValueError("Use a 2D or 3D vector.")
    length = magnitude(v)
    if length == 0:
        raise ValueError("Zero vector cannot be normalized.")
    return tuple(x / length for x in v)

if __name__ == "__main__":
    for vector in [(3, 4), (2, -2, 1)]:
        unit = normalize(vector)
        print("Original:", vector)
        print("Magnitude:", round(magnitude(vector), 3))
        print("Unit vector:", tuple(round(x, 3) for x in unit))
        print("Unit magnitude:", round(magnitude(unit), 3))
        print()

    assert normalize((3, 4)) == (0.6, 0.8)
    result = normalize((2, -2, 1))
    assert all(abs(a-b) < 1e-9 for a,b in zip(result,(2/3,-2/3,1/3)))
    assert math.isclose(magnitude(normalize((3, 4))), 1)

    try:
        normalize((0, 0))
    except ValueError:
        print("Zero vector check: handled correctly.")
    else:
        raise AssertionError("Zero vector should not be normalized.")
