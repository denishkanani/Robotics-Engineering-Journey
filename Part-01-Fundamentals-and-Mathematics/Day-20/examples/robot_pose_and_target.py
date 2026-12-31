"""Integrated 2D/3D robot pose and target example."""

import numpy as np

from robot_geometry_toolkit import (
    Pose2D,
    degrees_to_radians,
    radians_to_degrees,
    magnitude,
    relative_vector,
    distance_2d,
    rotation_y,
    rotation_z,
    homogeneous_transform_3d,
    compose_transforms,
    transform_point_3d,
    inverse_transform,
    GaussianEstimate,
    fuse_independent,
    sample_statistics,
    add_gaussian_noise,
)


def main():
    print("=" * 58)
    print("ROBOT GEOMETRY TOOLKIT — INTEGRATED EXAMPLE")
    print("=" * 58)

    # 1. Robot pose and target query in 2D.
    robot = Pose2D(
        x=2.0,
        y=1.0,
        heading_rad=degrees_to_radians(90)
    )
    target_world = np.array([2.0, 4.0])

    target_local = robot.world_to_local(target_world)
    target_distance = robot.distance_to(target_world)
    target_bearing = robot.bearing_to(target_world)

    print("\n2D ROBOT POSE AND TARGET")
    print("Robot pose:", robot)
    print("Target in world frame:", target_world)
    print("Target relative to robot:", np.round(target_local, 4))
    print("Target distance:", round(target_distance, 4), "m")
    print(
        "Target bearing relative to robot:",
        round(radians_to_degrees(target_bearing), 4),
        "degrees"
    )

    assert np.allclose(target_local, [3.0, 0.0])
    assert np.isclose(target_distance, 3.0)
    assert np.isclose(target_bearing, 0.0)

    # 2. Vector geometry.
    vector = np.array([3.0, 4.0])
    print("\nVECTOR GEOMETRY")
    print("Vector:", vector)
    print("Vector magnitude:", magnitude(vector))
    print(
        "Relative vector from (2, 1) to (5, 5):",
        relative_vector((2, 1), (5, 5))
    )
    print(
        "Distance from (2, 1) to (5, 5):",
        distance_2d((2, 1), (5, 5))
    )

    # 3. Compose two 3D transforms: World -> Base -> Tool.
    T_world_base = homogeneous_transform_3d(
        rotation_z(degrees_to_radians(45)),
        [1.0, 2.0, 0.5]
    )
    T_base_tool = homogeneous_transform_3d(
        rotation_y(degrees_to_radians(30)),
        [0.5, 0.0, 0.2]
    )

    T_world_tool = compose_transforms(
        T_world_base,
        T_base_tool
    )

    tool_point = np.array([0.1, 0.2, 0.3])
    point_world = transform_point_3d(T_world_tool, tool_point)
    point_recovered = transform_point_3d(
        inverse_transform(T_world_tool),
        point_world
    )

    print("\n3D TRANSFORMATION")
    print("World -> Tool transform:\n", np.round(T_world_tool, 4))
    print("Point in tool frame:", tool_point)
    print("Point in world frame:", np.round(point_world, 4))
    print("Recovered tool point:", np.round(point_recovered, 4))

    assert np.allclose(point_recovered, tool_point)

    # 4. Uncertainty and sensor fusion.
    readings = np.array([2.02, 1.98, 2.05, 1.97, 2.01])
    mean, variance, std = sample_statistics(readings)

    sensor_a = GaussianEstimate(2.04, 0.10 ** 2)
    sensor_b = GaussianEstimate(1.96, 0.20 ** 2)
    fused = fuse_independent([sensor_a, sensor_b])

    noisy_values = add_gaussian_noise(
        [2.0, 2.0, 2.0, 2.0],
        noise_std=0.02,
        seed=7
    )

    print("\nUNCERTAINTY AND SENSOR FUSION")
    print("Sample mean:", round(mean, 4), "m")
    print("Sample variance:", round(variance, 6), "m^2")
    print("Sample standard deviation:", round(std, 4), "m")
    print("Sensor A estimate:", sensor_a)
    print("Sensor B estimate:", sensor_b)
    print("Fused estimate:", fused)
    print("Fused standard deviation:", round(fused.standard_deviation, 4))
    print("Simulated noisy measurements:", np.round(noisy_values, 4))

    assert np.isclose(fused.mean, 2.024)
    assert fused.standard_deviation < sensor_a.standard_deviation

    print("\nALL INTEGRATED TOOLKIT CHECKS PASSED.")


if __name__ == "__main__":
    main()
