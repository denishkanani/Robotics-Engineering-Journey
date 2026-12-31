def dot(a, b):
    return sum(x*y for x,y in zip(a,b))

def in_robot_basis(world_vector, basis_x, basis_y):
    # This method assumes an orthonormal basis.
    if abs(dot(basis_x, basis_y)) > 1e-9:
        raise ValueError("Basis vectors must be perpendicular.")
    if abs(dot(basis_x, basis_x)-1) > 1e-9:
        raise ValueError("First basis vector must have unit length.")
    if abs(dot(basis_y, basis_y)-1) > 1e-9:
        raise ValueError("Second basis vector must have unit length.")

    return (dot(world_vector, basis_x), dot(world_vector, basis_y))

def reconstruct(local, basis_x, basis_y):
    return tuple(
        local[0]*basis_x[i] + local[1]*basis_y[i]
        for i in range(2)
    )

if __name__ == "__main__":
    world_vector = (3, 2)

    # Robot's local X points along world +Y.
    # Robot's local Y points along world -X.
    basis_x = (0, 1)
    basis_y = (-1, 0)

    local = in_robot_basis(world_vector, basis_x, basis_y)
    recovered = reconstruct(local, basis_x, basis_y)

    print("World vector:", world_vector)
    print("Robot X basis:", basis_x)
    print("Robot Y basis:", basis_y)
    print("Robot-frame components:", local)
    print("Reconstructed world vector:", recovered)

    assert local == (2, -3)
    assert recovered == world_vector
