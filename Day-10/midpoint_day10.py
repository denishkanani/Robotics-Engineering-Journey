
print("ROBOT MIDPOINT CALCULATOR")
print("-------------------------")

# Two 2D locations
point_a_2d = (1.0, 2.0)
point_b_2d = (4.0, 6.0)

# Calculate 2D midpoint
mid_x = (point_a_2d[0] + point_b_2d[0]) / 2
mid_y = (point_a_2d[1] + point_b_2d[1]) / 2

print("\n2D MIDPOINT")
print("-----------")
print(f"Point A: {point_a_2d}")
print(f"Point B: {point_b_2d}")
print(f"Midpoint X: {mid_x:.3f} m")
print(f"Midpoint Y: {mid_y:.3f} m")
print(f"2D Midpoint: ({mid_x:.3f}, {mid_y:.3f})")


# Two 3D locations
point_a_3d = (1.0, 2.0, 3.0)
point_b_3d = (4.0, 6.0, 8.0)

# Calculate 3D midpoint
mid_x_3d = (point_a_3d[0] + point_b_3d[0]) / 2
mid_y_3d = (point_a_3d[1] + point_b_3d[1]) / 2
mid_z_3d = (point_a_3d[2] + point_b_3d[2]) / 2

print("\n3D MIDPOINT")
print("-----------")
print(f"Point A: {point_a_3d}")
print(f"Point B: {point_b_3d}")

print(f"Midpoint X: {mid_x_3d:.3f} m")
print(f"Midpoint Y: {mid_y_3d:.3f} m")
print(f"Midpoint Z: {mid_z_3d:.3f} m")

print(
    f"3D Midpoint: "
    f"({mid_x_3d:.3f}, {mid_y_3d:.3f}, {mid_z_3d:.3f})"
)

print("\nMidpoint Calculation Completed!")
