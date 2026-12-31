def add(a, b):
    if len(a) != len(b) or len(a) not in (2,3):
        raise ValueError("Use matching 2D or 3D vectors")
    return tuple(x+y for x,y in zip(a,b))

if __name__ == "__main__":
    examples = [((2,3),(4,1)), ((1,2,3),(4,0,2)), ((-2,5),(3,-1))]
    for a,b in examples:
        print(a, "+", b, "=", add(a,b))
    assert add((2,3),(4,1)) == (6,4)
    assert add((1,2,3),(4,0,2)) == (5,2,5)
    assert add((-2,5),(3,-1)) == (1,4)
