import math

def cross(a,b):
    if len(a) != 3 or len(b) != 3:
        raise ValueError("Cross product requires 3D vectors")
    return (
        a[1]*b[2]-a[2]*b[1],
        a[2]*b[0]-a[0]*b[2],
        a[0]*b[1]-a[1]*b[0]
    )

if __name__ == "__main__":
    x,y = (1,0,0), (0,1,0)
    print("X cross Y:", cross(x,y))
    print("Y cross X:", cross(y,x))
    r,F = (0.5,0,0), (0,10,0)
    torque = cross(r,F)
    print("Torque:", torque, "N.m")
    print("Torque magnitude:", math.sqrt(sum(v*v for v in torque)), "N.m")
    assert cross(x,y) == (0,0,1)
    assert cross(y,x) == (0,0,-1)
    assert torque == (0,0,5)
