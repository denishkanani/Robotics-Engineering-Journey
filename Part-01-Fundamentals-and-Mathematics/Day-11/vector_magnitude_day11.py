import math

def magnitude(v):
    if len(v) not in (2, 3):
        raise ValueError("Use 2D or 3D vector")
    return math.sqrt(sum(x*x for x in v))

if __name__ == "__main__":
    for v in [(3,4), (3,4,12), (5,12), (2,3,6)]:
        print(v, "magnitude =", round(magnitude(v), 3))
    assert math.isclose(magnitude((3,4)), 5)
    assert math.isclose(magnitude((3,4,12)), 13)
    assert math.isclose(magnitude((5,12)), 13)
    assert math.isclose(magnitude((2,3,6)), 7)
