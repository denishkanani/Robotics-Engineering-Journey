import math

def dot(a,b):
    if len(a) != len(b) or len(a) not in (2,3):
        raise ValueError("Use matching 2D or 3D vectors")
    return sum(x*y for x,y in zip(a,b))

def magnitude(v):
    return math.sqrt(sum(x*x for x in v))

def angle(a,b):
    denominator = magnitude(a)*magnitude(b)
    if denominator == 0:
        raise ValueError("Zero vector has no defined angle")
    c = max(-1, min(1, dot(a,b)/denominator))
    return math.degrees(math.acos(c))

if __name__ == "__main__":
    a,b = (2,3), (4,1)
    print("A dot B:", dot(a,b))
    print("Angle:", round(angle(a,b),3), "degrees")
    print("Perpendicular dot:", dot((1,0),(0,1)))
    assert dot(a,b) == 11
    assert dot((1,0),(0,1)) == 0
