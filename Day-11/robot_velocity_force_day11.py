import math

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

def magnitude(v):
    return math.sqrt(sum(x*x for x in v))

if __name__ == "__main__":
    v = add((1.5,0.5),(0.5,1.5))
    print("Resultant velocity:", v, "m/s")
    print("Speed:", round(magnitude(v),3), "m/s")

    force = add((6,0),(0,8))
    mass = 2.0
    acceleration = tuple(x/mass for x in force)

    print("Net force:", force, "N")
    print("Force magnitude:", magnitude(force), "N")
    print("Mass:", mass, "kg")
    print("Acceleration:", acceleration, "m/s^2")

    assert v == (2,2)
    assert force == (6,8)
    assert acceleration == (3,4)
    assert math.isclose(magnitude(acceleration),5)
