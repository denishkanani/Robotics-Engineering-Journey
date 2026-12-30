# Day 11 — Vectors and Vector Operations

## Topics
- 2D and 3D vector components and magnitude
- Vector addition and subtraction
- Dot product and angle between vectors
- Cross product and right-hand rule
- Robot velocity, force, acceleration and torque

## Robotics Applications
Vectors represent robot position, displacement, velocity, acceleration and force.
They are used in navigation, target-relative geometry, robot-arm calculations
and rotational mechanics.

## Practical Files
- vector_components_day11.py: magnitude and angle to X/Y components
- vector_magnitude_day11.py: 2D and 3D magnitude
- vector_addition_day11.py: vector addition
- vector_subtraction_day11.py: relative vectors
- dot_product_day11.py: alignment and angle
- cross_product_day11.py: 3D cross product and torque
- robot_velocity_force_day11.py: velocity, net force and acceleration

## Run
From the repository root activate the environment with:
source Day-01/.venv/bin/activate

Then run:
for file in Day-11/*_day11.py; do python3 "$file"; done

## Key Results
- 10 m at 30 degrees gives X=8.660 and Y=5.000.
- Magnitude of (3,4) is 5; magnitude of (3,4,12) is 13.
- (2,3)+(4,1)=(6,4).
- Target (7,7) relative to robot (2,3) is (5,4).
- Dot product of (2,3) and (4,1) is 11.
- X cross Y points along positive Z.
- Example resultant velocity is (2,2) m/s.
- Example net force is (6,8) N; for 2 kg, acceleration is (3,4) m/s^2.

Each practical includes numerical assertions for verification.
