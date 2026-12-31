# Robotics Engineering Journey

A practical, day-by-day learning repository documenting my journey towards AI Robotics Engineering, with a strong foundation in Python, AI/ML, computer vision, sensing, and robot control.

**Career direction:** AI/ML Engineering · Deep Learning · Robotics · Python

## What This Repository Demonstrates

- Python-based robotics and sensor simulations
- Sensor noise, calibration, filtering, and sensor fusion
- Computer vision practice using OpenCV
- Object detection and tracking exercises
- Finite-state-machine decision logic and obstacle avoidance
- Differential-drive motion, wheel encoders, and odometry
- Linux / Ubuntu command-line and Git-based project workflow

## Learning Log

| **Study Day** | **Main Focus** | **Repository Folder** |
| ------------- | -------------- | --------------------- |
| Day 01 | Robotics fundamentals, Linux, sensing, filtering, sensor fusion, Kalman filter | [Day-01](https://github.com/denishkanani/Robotics-Engineering-Journey/tree/main/Day-01) |
| Day 02 | Computer vision, image processing, object tracking, YOLO practice | [Day-02](https://github.com/denishkanani/Robotics-Engineering-Journey/tree/main/Day-02) |
| Day 03 | Robot decision-making, FSM, obstacle avoidance, control | [Day-03](https://github.com/denishkanani/Robotics-Engineering-Journey/tree/main/Day-03) |
| Day 04 | Coordinate frames, differential-drive kinematics, encoders, odometry | [Day-04](https://github.com/denishkanani/Robotics-Engineering-Journey/tree/main/Day-04) |
| Day 05 | Robotics mathematics, vectors, vector addition, magnitude, direction, robot vector motion | [Day-05](https://github.com/denishkanani/Robotics-Engineering-Journey/tree/main/Day-05) |
| Day 06 | Robotics mathematics, matrices, matrix operations, rotation matrices, coordinate transformations | [Day-06](https://github.com/denishkanani/Robotics-Engineering-Journey/tree/main/Day-06) |
| Day 07 | 3D coordinate systems, 3D vectors, translation, Roll-Pitch-Yaw rotations, combined rotations, 4x4 homogeneous transformations | [Day-07](https://github.com/denishkanani/Robotics-Engineering-Journey/tree/main/Day-07) |
| Day 08 | Trigonometry for robotics: degrees/radians, right triangles, sin/cos/tan, atan2, heading and direction | [Day-08](https://github.com/denishkanani/Robotics-Engineering-Journey/tree/main/Day-08) |
| Day 09 | Trigonometry for robot motion: bearing, projection, triangle solving, angular wraparound; heading and travel distance to x-y displacement | [Day-09](https://github.com/denishkanani/Robotics-Engineering-Journey/tree/main/Day-09) |
| Day 10 | Coordinate geometry: 2D/3D points, distance, midpoint, slope, lines, planes and robot-to-target geometry | [Day-10](https://github.com/denishkanani/Robotics-Engineering-Journey/tree/main/Day-10) |
| Day 11 | Vectors and vector operations: components, magnitude, addition, subtraction, dot and cross products | [Day-11](https://github.com/denishkanani/Robotics-Engineering-Journey/tree/main/Day-11) |
| Day 12 | Vector applications: normalization, projection, relative vectors and coordinate basis | [Day-12](https://github.com/denishkanani/Robotics-Engineering-Journey/tree/main/Day-12) |
| Day 13 | Linear algebra: scalars, vectors, matrices, dimensions, matrix operations and NumPy robotics calculations | [Day-13](https://github.com/denishkanani/Robotics-Engineering-Journey/tree/main/Day-13) |
| Day 14 | Matrix transformations: identity, inverse, transpose, rotation, scaling and homogeneous coordinates | [Day-14](https://github.com/denishkanani/Robotics-Engineering-Journey/tree/main/Day-14) |
| Day 15 | 3D geometry and rotations: coordinate frames, X/Y/Z rotations, roll-pitch-yaw and quaternion motivation | [Day-15](https://github.com/denishkanani/Robotics-Engineering-Journey/tree/main/Day-15) |
| Day 16 | Homogeneous transformations: 4×4 transforms, composition, inverse transforms and coordinate frame trees | [Day-16](https://github.com/denishkanani/Robotics-Engineering-Journey/tree/main/Day-16) |
| Day 17 | Calculus for robotics: derivatives, rates, numerical differentiation, integrals and numerical integration | [Day-17](https://github.com/denishkanani/Robotics-Engineering-Journey/tree/main/Day-17) |
| Day 18 | Probability and statistics: distributions, mean, variance, covariance, Bayes rule and sensor uncertainty | [Day-18](https://github.com/denishkanani/Robotics-Engineering-Journey/tree/main/Day-18) |
| Day 19 | Optimization foundations: cost functions, gradients, gradient descent, least squares and constraints | [Day-19](https://github.com/denishkanani/Robotics-Engineering-Journey/tree/main/Day-19) |

## Scope

This is an educational learning project. Robot movement, sensor readings, and hardware behaviours in the exercises are simulated unless a section explicitly says otherwise. The repository does not claim to control a physical robot.

---

## Learning Goals

- Robotics Fundamentals
- Python and C++
- Linux and Ubuntu
- Robot Operating System (ROS 2)
- Sensors and Sensor Fusion
- Computer Vision and AI
- Autonomous Navigation
- Robotics Simulation
- Physical AI

## Day 01 - Robotics Fundamentals

### Topics Covered

1. Robotics Fundamentals
2. Linux Commands and Filesystem
3. Linux Permissions
4. Python Robot Position Simulation
5. Ultrasonic Sensor Simulation
6. Sensor Noise and Calibration
7. Sampling Rate
8. Moving Average Filter
9. Weighted Sensor Fusion
10. Kalman Filter

### Python Projects

| File | Description |
|---|---|
| robot_day1.py | First Robot Simulation |
| sensor_demo.py | Obstacle Detection |
| sensor_advanced.py | Sensor Calibration and Filtering |
| sensor_fusion.py | Weighted Sensor Fusion |
| kalman_filter.py | 1D Kalman Filter |

## How to Run

Go to the Day-01 directory:

```bash
cd Day-01
```

Activate the Python environment from Day-01:

`source .venv/bin/activate`

Run the programs from Day-01:

`python robot_day1.py`
`python sensor_demo.py`
`python sensor_advanced.py`
`python sensor_fusion.py`
`python kalman_filter.py`


## Day 02 - Computer Vision and AI Perception

### Topics Covered

1. Image Processing with OpenCV
2. Image Pixels and BGR Color Space
3. Grayscale and HSV Color Spaces
4. HSV Color Detection
5. Object Contours and Bounding Boxes
6. Object Tracking Simulation
7. Video Frames and FPS
8. Deep Learning with PyTorch
9. YOLO26 Nano Object Detection
10. Robot Vision Perception System

### Python Projects

| File | Description |
|---|---|
| perception_day2.py | Create and Read a Synthetic Robot Scene |
| color_spaces_day2.py | BGR, Grayscale and HSV Conversion |
| color_detection_day2.py | Blue and Yellow Color Detection |
| contours_day2.py | Contours and Bounding Boxes |
| object_tracking_day2.py | Single Object Tracking Simulation |
| video_frames_day2.py | Create and Read Video Frames |
| yolo_detection_day2.py | YOLO26 Object Detection |
| robot_perception_day2.py | Robot Vision Mini Project |

### Practical Outputs

- robot_scene.png
- robot_scene_gray.png
- blue_mask.png
- yellow_mask.png
- blue_detected.png
- yellow_detected.png
- robot_objects_detected.png
- tracking_frame_01.png to tracking_frame_09.png
- tracking_demo.avi
- robot_perception_output.jpg

### Python Environment and Dependencies

Activate the Python environment:

`source Day-01/.venv/bin/activate`

Install OpenCV:

`python -m pip install numpy opencv-python-headless`

Install PyTorch CPU version:

`python -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu`

Install Ultralytics:

`python -m pip install -U ultralytics-opencv-headless`

### Run Day 02 Projects

Go to the Day-02 directory:

`cd Day-02`

Run the Python programs:

`python perception_day2.py`

`python color_spaces_day2.py`

`python color_detection_day2.py`

`python contours_day2.py`

`python object_tracking_day2.py`

`python video_frames_day2.py`

`python yolo_detection_day2.py`

`python robot_perception_day2.py`

Note: YOLO model weights are downloaded automatically when required.


## Day 03 - Robot Decision Making and Control

### Topics Covered

1. Robotics Architecture - Five Core Functionalities
2. Python Decision Making with if, elif and else
3. Logical Operators - AND, OR and NOT
4. Obstacle Avoidance Logic
5. Finite State Machine (FSM)
6. Robot States and State Transitions
7. Differential Drive Robot Control
8. Linear Velocity and Angular Velocity
9. Open-loop and Closed-loop Control
10. Encoder Feedback and Position Error
11. Proportional Controller (P Controller)
12. Autonomous Obstacle Avoiding Robot Simulation

### Python Projects

| File | Description |
|---|---|
| decision_logic_day3.py | Basic Robot Decision Logic |
| decision_logic_advanced_day3.py | Multiple Condition Decision Logic |
| obstacle_avoidance_day3.py | Front, Left and Right Obstacle Avoidance |
| robot_fsm_day3.py | Finite State Machine Simulation |
| motor_control_day3.py | Differential Drive Motor Control |
| open_closed_loop_day3.py | Open-loop and Closed-loop Control |
| p_controller_day3.py | Proportional Controller Simulation |
| autonomous_robot_day3.py | Autonomous Robot Mini Project |

### Mini Project Results

- Target Distance: 100 cm
- Final Simulated Position: 98.03 cm
- Final Error: 1.97 cm
- Stop Tolerance: 2 cm
- Final Robot State: STOP

### Run Day 03 Projects

Activate the Python environment:

`source Day-01/.venv/bin/activate`

Go to the Day-03 directory:

`cd Day-03`

Run the programs:

`python decision_logic_day3.py`

`python decision_logic_advanced_day3.py`

`python obstacle_avoidance_day3.py`

`python robot_fsm_day3.py`

`python motor_control_day3.py`

`python open_closed_loop_day3.py`

`python p_controller_day3.py`

`python autonomous_robot_day3.py`

Note: Day 03 projects use Python standard library only.
All robot sensors and motor movements are simulated.

## Day 04 - Robot Kinematics and Odometry

### Topics Covered

1. Coordinate Systems - World Frame and Robot Frame
2. Robot Pose - X, Y and Theta
3. Robot 2D Movement and Position Updates
4. Differential Drive Kinematics
5. Wheel RPM, Linear Speed and Distance
6. Wheel Encoder and Tick-to-Distance Conversion
7. Robot Odometry and Pose Estimation
8. Midpoint Integration
9. Differential Drive Robot Kinematics Mini Project

### Python Projects

| File | Description |
|---|---|
| coordinate_system_day4.py | World and Robot Coordinate Systems |
| robot_pose_day4.py | Robot Position and Orientation |
| robot_2d_movement_day4.py | 2D Robot Movement Simulation |
| differential_drive_kinematics_day4.py | Differential Drive Kinematics |
| wheel_rpm_day4.py | Wheel RPM, Speed and Distance |
| odometry_day4.py | Encoder-Based Robot Odometry |
| kinematics_mini_project_day4.py | Complete Differential Drive Robot Simulator |

### Mini Project Results

**Odometry Simulation**
- Final X Position: 0.7629 m
- Final Y Position: 0.1361 m
- Final Heading: 22.5 degrees

**Differential Drive Kinematics Simulator**
- Movement Scenarios: Straight, Turn Left, Turn Right, Rotate Left and Move Backward
- Final X Position: 2.0444 m
- Final Y Position: -0.2489 m
- Final Heading: 90 degrees

### Run Day 04 Projects

Activate the Python environment from the project root:

`source Day-01/.venv/bin/activate`

Go to the Day-04 directory:

`cd Day-04`

Run the programs:

`python coordinate_system_day4.py`

`python robot_pose_day4.py`

`python robot_2d_movement_day4.py`

`python differential_drive_kinematics_day4.py`

`python wheel_rpm_day4.py`

`python odometry_day4.py`

`python kinematics_mini_project_day4.py`

Note: All Day 04 robot movements, wheel rotations and encoder readings are simulated. No physical robot hardware is controlled.

## Day 05 - Robotics Mathematics: Vectors

### Topics Covered

1. Scalars vs Vectors
2. Position, Distance and Displacement
3. Vector Components - X and Y
4. Vector Addition and Subtraction
5. Vector Magnitude and Direction
6. Degrees and Radians Conversion
7. Robot Vector Motion Simulation
8. Robot Position Updates using Vector Addition

### Python Projects

| File | Description |
|---|---|
| vectors_intro_day5.py | Introduction to Scalars and Vectors |
| position_distance_day5.py | Robot Position, Distance and Displacement |
| vector_components_day5.py | Vector X and Y Components |
| vector_addition_day5.py | Vector Addition and Subtraction |
| vector_magnitude_direction_day5.py | Vector Magnitude and Direction |
| vector_motion_project_day5.py | Complete Robot Vector Motion Simulator |

### Mini Project Results

- Initial Position: (1, 2)
- Final Position: (1, 6)
- Total Distance: 9.00 m
- Displacement: (0, 4)
- Displacement Magnitude: 4.00 m
- Displacement Direction: 90 degrees (North)

### Run Day 05 Projects

Activate the Python environment:

`source Day-01/.venv/bin/activate`

Go to the Day-05 directory:

`cd Day-05`

Run the programs:

`python vectors_intro_day5.py`

`python position_distance_day5.py`

`python vector_components_day5.py`

`python vector_addition_day5.py`

`python vector_magnitude_direction_day5.py`

`python vector_motion_project_day5.py`

Note: All robot movements are simulated using Python vector mathematics. No physical robot hardware is controlled.

## Day 06 - Robotics Mathematics: Matrices and Coordinate Transformations

### Topics Covered

1. Matrix Fundamentals - Rows, Columns and Elements
2. Matrix Addition and Subtraction
3. Matrix Multiplication
4. Identity Matrix and Inverse Matrix
5. Determinant of a 2x2 Matrix
6. 2D Rotation Matrix
7. World Frame and Robot Frame
8. Homogeneous Coordinates
9. Coordinate Transformation and Inverse Transformation
10. Robot Coordinate Transformation Mini Project

### Python Projects

| File | Description |
|---|---|
| matrix_fundamentals_day6.py | Matrix Fundamentals |
| matrix_add_subtract_day6.py | Matrix Addition and Subtraction |
| matrix_multiplication_day6.py | Matrix Multiplication |
| identity_inverse_day6.py | Identity and Inverse Matrix |
| rotation_matrix_day6.py | 2D Rotation Simulation |
| coordinate_transform_day6.py | Robot Coordinate Transformation |
| robot_transformation_project_day6.py | Complete Robot Transformation Project |

### Mini Project Results

Robot World Position: (2, 1)
Robot Heading: 90 degrees

| Object | Robot Frame | World Frame |
|---|---|---|
| Front Object | (3, 0) | (2, 4) |
| Left Object | (0, 2) | (0, 1) |
| Rear Object | (-1, 0) | (2, 0) |

- Inverse Transformation recovered all original coordinates.
- T multiplied by T-inverse produced the Identity Matrix.
- Final Test Score: 5/5

### Run Day 06 Projects

Activate the Python environment:

`source Day-01/.venv/bin/activate`

Go to the Day-06 directory:

`cd Day-06`

Run:

`python matrix_fundamentals_day6.py`

`python matrix_add_subtract_day6.py`

`python matrix_multiplication_day6.py`

`python identity_inverse_day6.py`

`python rotation_matrix_day6.py`

`python coordinate_transform_day6.py`

`python robot_transformation_project_day6.py`

Note: All robot positions and coordinate transformations are simulated using Python.

## Day 07 - 3D Mathematics and Homogeneous Transformations

### Topics Covered

1. 3D Coordinate Systems and Robot Frames
2. 3D Vectors and Direction
3. 3D Vector Magnitude
4. 3D Translation
5. 3D Rotation - Roll (X), Pitch (Y), Yaw (Z)
6. Combined 3D Rotations and Rotation Order
7. 4x4 Homogeneous Transformation Matrix
8. Combining Rotation and Translation

### Python Projects

| File | Description |
|---|---|
| coordinate_system_3d_day7.py | 3D Coordinate Systems |
| vectors_3d_day7.py | 3D Vectors |
| vector_magnitude_3d_day7.py | 3D Vector Magnitude |
| translation_3d_day7.py | 3D Translation |
| rotation_3d_day7.py | X, Y and Z Axis Rotations |
| combined_rotation_day7.py | Combined 3D Rotations |
| homogeneous_translation_day7.py | 4x4 Homogeneous Translation |
| homogeneous_transform_3d_day7.py | Combined Rotation and Translation |

### Practical Results

- Magnitude of vector (4, 4, 7): 9 units
- Sequential 90-degree X, Y and Z rotations of (1, 2, 3): (3, 2, -1)
- Combined rotation challenge result: (3, 1, 2)
- Homogeneous translation: (1, 2, 3) -> (3, 5, 4)
- Z-axis 90-degree rotation with translation: (1, 0, 0) -> (2, 4, 1)
- Rotation and translation challenge: (1, 1, 2) -> (0, 3, 5)

### Important Formulas

- 3D Vector Magnitude: sqrt(x^2 + y^2 + z^2)
- Translation: P_new = P_old + t
- X then Y then Z rotation (column-vector convention): R = Rz * Ry * Rx
- Homogeneous Coordinates: P = [x, y, z, 1]
- Homogeneous Transformation: P_new = T * P

### Run Day 07 Projects

Activate the Python environment from the repository root:

`source Day-01/.venv/bin/activate`

Go to the Day-07 directory:

`cd Day-07`

Run the programs:

`python coordinate_system_3d_day7.py`

`python vectors_3d_day7.py`

`python vector_magnitude_3d_day7.py`

`python translation_3d_day7.py`

`python rotation_3d_day7.py`

`python combined_rotation_day7.py`

`python homogeneous_translation_day7.py`

`python homogeneous_transform_3d_day7.py`

### Final Test

- Day 07 Final Test: 10/10

Note: All Day 07 transformations and robot movements are mathematical simulations using Python. No physical robot hardware is controlled.


## Day 08 – Trigonometry for Robotics

**Topics:**
- Degrees and radians
- Right-angle triangle and Pythagoras
- Sin, Cos and Tan
- X/Y movement components
- atan2() and direction
- Robot heading and movement
- Target navigation
- Autonomous robot direction simulator

**Practical files:**
- angle_conversion_day8.py
- right_triangle_day8.py
- trigonometry_day8.py
- robot_xy_components_day8.py
- atan2_direction_day8.py
- robot_heading_day8.py
- robot_direction_simulator_day8.py

**Verified results:**
- Main simulator: X=9.414 m, Y=5.414 m
- Heading=45 degrees
- Total distance=14 m
- Displacement=10.860 m
- Challenge: X=12 m, Y=6 m
- Challenge heading=0 degrees
- Final test=10/10
- Part 7 MCQ=5/5

**Run commands:**
- source Day-01/.venv/bin/activate
- cd Day-08
- python robot_direction_simulator_day8.py


## Day 09 - Trigonometry for Robot Motion

**Status: Completed**

### Topics Covered
1. Bearing and Robot Direction
2. Projection of Travel Distance into X-Y Components
3. Right-Triangle Solving
4. Angular Wraparound and Heading Normalization
5. Multiple Movement Commands and Final Robot Pose
6. Target Bearing and Relative Direction
7. Complete Robot Motion Calculator

### Python Projects

| File | Description |
|---|---|
| bearing_intro_day9.py | Robot Bearing and Target Direction |
| projection_day9.py | Travel Distance X-Y Projection |
| triangle_solving_day9.py | Triangle Distance and Angle Solver |
| angular_wraparound_day9.py | Heading Normalization and Shortest Turn |
| multiple_movement_day9.py | Multiple Movement Robot Simulator |
| target_navigation_day9.py | Target Bearing and Relative Navigation |
| robot_motion_calculator_day9.py | Compass Bearing to X-Y Motion Calculator |

### Important Formulas

- Compass Bearing: X = d sin(B), Y = d cos(B)
- Mathematical Heading: X = d cos(theta), Y = d sin(theta)
- Distance: sqrt(X^2 + Y^2)
- Compass Bearing = (90 - Mathematical Heading) modulo 360
- Heading Normalization = (Heading + Turn) modulo 360
- Shortest Heading Error = ((Target - Current + 180) modulo 360) - 180

### Verified Practical Results

- Bearing example: Distance 6.403 m, Math Direction 38.660 degrees, Compass Bearing 51.340 degrees.
- Projection: 10 m at 30 degrees gives X=8.660 m, Y=5.000 m.
- Projection challenge: 12 m at 120 degrees gives X=-6.000 m, Y=10.392 m.
- Triangle: X=6 m, Y=8 m gives Distance 10 m and Heading 53.130 degrees.
- Triangle challenge: X=5 m, Y=12 m gives Distance 13 m and Heading 67.380 degrees.
- Angular wraparound: 370 degrees becomes 10 degrees; -45 degrees becomes 315 degrees.
- Multiple movement original: X=8 m, Y=4 m, Total Distance 12 m, Displacement 8.944 m.
- Multiple movement challenge: X=0 m, Y=6 m, Total Distance 12 m, Displacement 6 m.
- Target navigation: Target Distance 6.403 m, Heading Error +48.660 degrees.
- Motion calculator original: X=4.330 m, Y=2.500 m, Total Distance 19 m, Displacement 5 m.
- Motion calculator challenge: X=5.657 m, Y=5.657 m, Total Distance 28 m, Displacement 8 m.

### Assessment
- Part 6 MCQ: 5/5
- Part 7 MCQ: 4/5
- Final Test: 8/10

### Run Day 09

`source Day-01/.venv/bin/activate`

`cd Day-09`

`python robot_motion_calculator_day9.py`

Note: All Day 09 robot movements are mathematical simulations. No physical robot hardware is controlled.


## Day 10 - Coordinate Geometry

**Status: Completed**

### Topics Covered
1. 2D and 3D Coordinate Points
2. 2D Distance Between Two Points
3. 3D Distance Between Two Points
4. Midpoint and Waypoint Calculation
5. Slope and Line Direction
6. 2D Lines and 3D Planes
7. Robot-to-Target Geometry Calculator

### Python Projects
| File | Description |
|---|---|
| coordinate_points_day10.py | Represent 2D and 3D Coordinates |
| distance_2d_day10.py | Calculate Horizontal Distance |
| distance_3d_day10.py | Calculate Full 3D Distance |
| midpoint_day10.py | Calculate Midpoint Waypoints |
| slope_day10.py | Calculate Slope and Line Direction |
| lines_planes_day10.py | 2D Line and 3D Plane Checks |
| robot_geometry_calculator_day10.py | Complete Robot-to-Target Geometry Calculator |

### Verified Practical Results
- 2D distance: (2, 3) to (7, 7) = 6.403; challenge (1, 2) to (4, 6) = 5.000.
- 3D distance: (2, 3, 5) to (7, 7, 10) = 8.124; challenge (1, 2, 3) to (4, 6, 8) = 7.071.
- 2D midpoint: (2, 3) and (8, 7) = (5, 5).
- 3D midpoint: (2, 3, 5) and (8, 7, 9) = (5, 5, 7).
- Challenge midpoint: 2D (2.5, 4); 3D (2.5, 4, 5.5).
- Slope examples: positive 0.667, negative -1, and vertical line = Undefined.
- 2D line example: -4x + 6y - 10 = 0; tested points on and off the line.
- 3D plane checks: Ground z = 0; Wall x = 5.

**Robot-to-Target Geometry Calculator**
- Original: Robot (2, 3, 1), Target (7, 7, 4).
- 2D distance = 6.403; 3D distance = 7.071.
- Mathematical direction = 38.66 degrees; Compass bearing = 51.34 degrees.
- Midpoint = (4.5, 5, 2.5); Slope = 0.8.
- Challenge: Robot (1, 2, 0), Target (4, 6, 3).
- 2D distance = 5.000; 3D distance = 5.831.
- Mathematical direction = 53.13 degrees; Compass bearing = 36.87 degrees.
- Midpoint = (2.5, 4, 1.5); Slope = 1.333.

### Assessment
- Part 5 MCQ: 4/5
- Part 6 MCQ: 5/5
- Part 7 MCQ: 5/5
- Final Test: 9/10

### Run Day 10

`source Day-01/.venv/bin/activate`

`cd Day-10`

`python robot_geometry_calculator_day10.py`

Note: All Day 10 coordinate, distance, line, plane and robot navigation exercises are mathematical simulations. No physical robot hardware is controlled.

<!-- DAY11_PROGRESS_START -->
## Day 11 — Vectors and Vector Operations

**Status:** Completed — seven Python practical files are included in `Day-11/`.

### Topics
- 2D/3D vector components and magnitude
- Vector addition and subtraction
- Dot product and angle between vectors
- Cross product, right-hand rule and torque
- Robot velocity, net force and acceleration

### Python Practicals
| File | Purpose |
|---|---|
| `vector_components_day11.py` | Convert magnitude and angle into X/Y components |
| `vector_magnitude_day11.py` | Calculate 2D and 3D vector magnitude |
| `vector_addition_day11.py` | Add 2D and 3D vectors |
| `vector_subtraction_day11.py` | Calculate relative and difference vectors |
| `dot_product_day11.py` | Calculate dot product and angle |
| `cross_product_day11.py` | Calculate 3D cross product and torque |
| `robot_velocity_force_day11.py` | Simulate resultant velocity, net force and acceleration |

### Key Examples
- Components example: 12 m at 60° gives X=6.000 and Y=10.392.
- Magnitude: (3, 4) = 5; (3, 4, 12) = 13.
- Addition: (2, 3) + (4, 1) = (6, 4).
- Relative target vector: target (7, 7) minus robot (2, 3) = (5, 4).
- Dot product: (2, 3) · (4, 1) = 11.
- Cross product: X-axis × Y-axis = positive Z-axis.
- Velocity example: resultant (2, 2) m/s; speed ≈ 2.828 m/s.
- Force example: net force (6, 8) N; at 2 kg, acceleration = (3, 4) m/s².

**Revision test:** 9/10.

**Run all Day 11 practicals from the repository root:**
```bash
source Day-01/.venv/bin/activate
for file in Day-11/*_day11.py; do python3 "$file"; done
```

**Verification note:** The practical files include numerical examples and assertion checks where applicable. No separate Day-11 README is maintained; this root README is the project documentation.
<!-- DAY11_PROGRESS_END -->

<!-- DAY12_PROGRESS_START -->
## Day 12 — Vector Applications

**Status:** Completed — all five practical scripts executed successfully and the Python compile check passed.

### Topics
- Unit-vector normalization
- Scalar and vector projection
- Relative target and obstacle vectors
- Orthonormal coordinate basis
- Robot navigation vectors

### Python Practicals
| File | Purpose |
|---|---|
| `vector_normalization_day12.py` | Normalize 2D/3D vectors and handle the zero vector |
| `vector_projection_day12.py` | Calculate scalar and vector projections |
| `relative_vectors_day12.py` | Calculate target and obstacle vectors relative to the robot |
| `coordinate_basis_day12.py` | Convert coordinates between world and robot bases |
| `robot_navigation_vectors_day12.py` | Combine vector applications in a navigation simulation |

### Verified Practical Results
- Normalize (3, 4) → (0.600, 0.800), with unit magnitude 1.
- Normalize (2, -2, 1) → approximately (0.667, -0.667, 0.333).
- Project (4, 3) onto X → (4, 0); onto Y → (0, 3).
- Project (3, 4) onto direction (1, 1) → (3.5, 3.5).
- Robot (2, 3), target (7, 7): relative vector (5, 4), distance 6.403.
- Robot (2, 3), obstacle (5, 4): relative vector (3, 1), distance 3.162.
- World vector (3, 2) in the 90°-rotated robot basis → (2, -3); reconstruction returns (3, 2).
- Navigation simulator: target vector (6, 4), distance 7.211, unit direction ≈ (0.832, 0.555).
- Navigation simulator obstacle vector (3, 1), distance 3.162.
- Velocity projection along target direction ≈ (1.385, 0.923).

**Revision test:** 10/10.

**Run all Day 12 practicals from the repository root:**
```bash
source Day-01/.venv/bin/activate
for file in Day-12/*_day12.py; do python3 "$file"; done
```

**Verification:** All five scripts ran, numerical assertions passed, and `python3 -m compileall -q Day-12` succeeded. The exercises are software simulations; no physical robot hardware is controlled.
<!-- DAY12_PROGRESS_END -->

<!-- DAY13_PROGRESS_START -->
## Day 13 — Linear Algebra Foundations

**Status:** Completed — all six Python practicals passed their numerical assertions and the compile check succeeded.

### Topics
- Scalars, vectors and matrices
- NumPy arrays, dimensions, rows, columns and indexing
- Matrix addition, subtraction and scalar multiplication
- Element-wise multiplication versus matrix multiplication
- Matrix transpose, row sums and column sums
- Differential-drive robot wheel-speed calculations using matrices

### Python Practicals
| File | Purpose |
|---|---|
| `scalar_vector_matrix_day13.py` | Demonstrate scalar, vector and matrix structures |
| `matrix_dimensions_day13.py` | Inspect matrix shape, rows, columns and indexing |
| `matrix_add_subtract_day13.py` | Perform matrix addition, subtraction and scalar multiplication |
| `matrix_multiplication_day13.py` | Compare element-wise and matrix multiplication |
| `matrix_transpose_day13.py` | Calculate transpose and row/column sums |
| `robot_wheel_matrix_day13.py` | Convert differential-drive wheel speeds into robot velocity |

### Verified Practical Results
- Scalar shape: `()`, vector shape: `(2,)`, matrix shape: `(2, 3)`.
- Position matrix shape: `(3, 2)`.
- Matrix addition: `[[6, 8], [10, 12]]`.
- Matrix subtraction: `[[-4, -4], [-4, -4]]`.
- Matrix product of a `(2, 3)` and `(3, 2)` matrix: `[[58, 64], [139, 154]]`.
- Transpose converts shape `(2, 3)` into `(3, 2)`.
- Differential-drive example: forward velocity `0.500 m/s`; angular velocity approximately `0.667 rad/s`.
- Equal wheel speeds produce approximately zero angular velocity.

**Revision test:** 9/10.

**Environment:** NumPy 2.5.5.

**Run all Day 13 practicals from the repository root:**
```bash
source Day-01/.venv/bin/activate
for file in Day-13/*_day13.py; do python3 "$file"; done
```

**Verification:** All six scripts executed successfully, numerical assertions passed, and `python3 -m compileall -q Day-13` succeeded. The robot calculations are software simulations; no physical robot hardware is controlled.
<!-- DAY13_PROGRESS_END -->

<!-- DAY14_PROGRESS_START -->
## Day 14 — Matrix Transformations

**Status:** Completed — all six Python practicals passed numerical assertions and the compile check succeeded.

### Topics
- Identity matrix and its role in preserving matrices
- Matrix transpose and inverse
- 2D rotation matrix and rotation properties
- Scaling matrix
- Homogeneous coordinates and 2D rigid transformations
- Robot-frame to world-frame transformations
- Transformation composition and order of operations

### Python Practicals
| File | Purpose |
|---|---|
| `matrix_identity_inverse_day14.py` | Demonstrate identity, transpose and inverse |
| `rotation_matrix_day14.py` | Rotate a 2D point using a rotation matrix |
| `scaling_matrix_day14.py` | Scale and recover a 2D point |
| `homogeneous_transform_day14.py` | Apply rotation and translation in one transform |
| `robot_world_transform_day14.py` | Transform multiple robot-frame points into world coordinates |
| `transformation_composition_day14.py` | Compare transformation composition orders |

### Verified Practical Results
- Matrix multiplied by identity remains unchanged; multiplying a matrix by its inverse gives identity within floating-point tolerance.
- A 90° counter-clockwise rotation maps (3, 0) to approximately (0, 3).
- Scaling (3, 4) by factors (2, 0.5) gives (6, 2).
- Robot at (2, 1), heading 90°, transforms local point (3, 0) to world point (2, 4).
- Applying the inverse transform recovers the original robot-frame points.
- Rotate-then-translate gives (2, 4), while translate-then-rotate gives (-1, 5), demonstrating that transformation order matters.

**Revision test:** 9/10.

**Environment:** NumPy 2.5.5.

**Run all Day 14 practicals from the repository root:**
```bash
source Day-01/.venv/bin/activate
for file in Day-14/*_day14.py; do python3 "$file"; done
```

**Verification:** All six scripts executed successfully, numerical assertions passed, and `python3 -m compileall -q Day-14` succeeded. The robot transformations are software simulations; no physical robot hardware is controlled.
<!-- DAY14_PROGRESS_END -->

<!-- DAY15_PROGRESS_START -->
## Day 15 — 3D Geometry and Rotations

**Status:** Completed — all six Python practicals passed numerical assertions and the compile check succeeded.

### Topics
- 3D coordinate frames and X/Y/Z basis axes
- Right-hand rule for positive rotation
- Rotation matrices about X, Y and Z axes
- Roll, Pitch and Yaw orientation
- Combined RPY rotation using the adopted convention `Rz @ Ry @ Rx`
- Quaternion representation `[w, x, y, z]` and conversion to a rotation matrix
- Rotation matrix properties: orthogonality and determinant 1

### Python Practicals
| File | Purpose |
|---|---|
| `coordinate_frames_day15.py` | Demonstrate 3D axes, basis vectors and point magnitude |
| `rotation_x_day15.py` | Rotate a 3D point around the X-axis |
| `rotation_y_day15.py` | Rotate a 3D point around the Y-axis |
| `rotation_z_day15.py` | Rotate a 3D point around the Z-axis |
| `rpy_rotation_day15.py` | Apply combined Roll-Pitch-Yaw rotations |
| `quaternion_motivation_day15.py` | Build a unit quaternion and convert it to a rotation matrix |

### Verified Practical Results
- Point (1, 2, 3) magnitude: approximately 3.7417.
- X-axis 90° rotation: (1, 2, 3) → (1, -3, 2).
- Y-axis 90° rotation: (1, 2, 3) → (3, 2, -1).
- Z-axis 90° rotation: (1, 2, 3) → (-2, 1, 3).
- Combined 90° roll, pitch and yaw under the adopted convention maps (1, 2, 3) to (3, 2, -1); applying the inverse recovers the original point.
- 90° Z-axis quaternion: approximately [0.7071, 0, 0, 0.7071]; its rotation matrix maps (1, 0, 0) to (0, 1, 0).
- Rotation matrices passed orthogonality and determinant checks.

**Revision test:** 8/10.

**Environment:** NumPy 2.5.5.

**Run all Day 15 practicals from the repository root:**
```bash
source Day-01/.venv/bin/activate
for file in Day-15/*_day15.py; do python3 "$file"; done
```

**Verification:** All six scripts executed successfully, numerical assertions passed, and `python3 -m compileall -q Day-15` succeeded. These are software-based geometry and orientation simulations; no physical robot hardware is controlled.
<!-- DAY15_PROGRESS_END -->

<!-- DAY16_PROGRESS_START -->
## Day 16 — Homogeneous Transformations

**Status:** Completed — all six Python practicals passed numerical assertions and the compile check succeeded.

### Topics
- 4×4 homogeneous transformation matrices
- Combining 3D rotation and translation
- Rigid transformations
- Transformation composition with column-vector convention
- Inverse rigid transformations
- Robot coordinate frame trees: World, Base, Arm, Tool and Camera
- Multi-point transformations and recovery into the source frame

### Python Practicals
| File | Purpose |
|---|---|
| `homogeneous_matrix_4x4_day16.py` | Build and apply a 4×4 homogeneous transform |
| `rigid_transform_3d_day16.py` | Combine 3D rotation and translation |
| `compose_transformations_day16.py` | Compose World-to-Base and Base-to-Tool transforms |
| `inverse_transform_day16.py` | Recover robot-frame points using an inverse transform |
| `robot_frame_tree_day16.py` | Compose World, Base, Arm and Tool frames |
| `robot_3d_transform_project_day16.py` | Transform multiple camera points through a 3D robot frame chain |

### Verified Practical Results
- 4×4 transformation maps point (1, 0, 2, 1) to (2, 0, 2.5, 1).
- A combined 3D rigid transform successfully recovers its original point after inverse transformation.
- Composed World-to-Base and Base-to-Tool transformations match the step-by-step result.
- Inverse rigid transform multiplied by the original transform gives the 4×4 identity matrix.
- Frame tree Tool origin in World coordinates: (-1, 0, 3).
- Tool X-axis point in World coordinates: (-1, 1, 3).
- Camera points transformed into World coordinates and recovered back into Camera coordinates successfully.

**Revision test:** 10/10.

**Environment:** NumPy 2.5.5.

**Run all Day 16 practicals from the repository root:**
```bash
source Day-01/.venv/bin/activate
for file in Day-16/*_day16.py; do python3 "$file"; done
```

**Verification:** All six scripts executed successfully, numerical assertions passed, and `python3 -m compileall -q Day-16` succeeded. The robot and camera frame calculations are software simulations; no physical robot hardware is controlled.
<!-- DAY16_PROGRESS_END -->

<!-- DAY17_PROGRESS_START -->
## Day 17 — Calculus for Robotics

**Status:** Completed — all six Python practicals passed numerical assertions and the compile check succeeded.

### Topics
- Rates of change and average velocity
- Derivatives of position and velocity
- Numerical differentiation: forward differences and central differences
- Numerical acceleration from sampled velocity
- Integration of velocity to estimate displacement
- Numerical integration using the trapezoidal rule
- Distance versus signed displacement
- 2D robot motion analysis from sampled positions

### Python Practicals
| File | Purpose |
|---|---|
| `calculus_rates_day17.py` | Compare analytical and numerical derivatives |
| `numerical_velocity_day17.py` | Estimate velocity from sampled positions |
| `acceleration_day17.py` | Estimate acceleration from velocity samples |
| `integration_distance_day17.py` | Compare rectangle and trapezoidal integration |
| `signed_motion_day17.py` | Compare total distance and signed displacement |
| `robot_motion_calculus_project_day17.py` | Estimate 2D velocity, acceleration and cumulative path distance |

### Verified Practical Results
- For x(t) = t², average velocity from t=1 to t=3 is 4 m/s; numerical derivative at t=2 is approximately 4 m/s; acceleration is 2 m/s².
- Sampled positions produced forward interval velocities [0.5, 1.5, 2.5, 3.5] m/s.
- Constant acceleration example estimated 2 m/s² at every sample.
- Trapezoidal integration of velocity [0, 1, 2, 3] m/s over one-second intervals estimated 4.5 m.
- Signed-motion example produced 0 m displacement and 6 m total distance.
- 2D robot simulation estimated X acceleration 1 m/s² and Y acceleration 0.5 m/s²; cumulative path distance was approximately 8.9443 m.

**Revision test:** 8/10.

**Environment:** NumPy 2.5.5.

**Run all Day 17 practicals from the repository root:**
```bash
source Day-01/.venv/bin/activate
for file in Day-17/*_day17.py; do python3 "$file"; done
```

**Verification:** All six scripts executed successfully, numerical assertions passed, and `python3 -m compileall -q Day-17` succeeded. The motion and sensor calculations are software simulations; no physical robot hardware is controlled.
<!-- DAY17_PROGRESS_END -->

<!-- DAY18_PROGRESS_START -->
## Day 18 — Probability and Statistics

**Status:** Completed — all six Python practicals passed numerical assertions and the compile check succeeded.

### Topics
- Discrete and continuous probability distributions
- Normal and uniform distributions
- Mean, population/sample variance and standard deviation
- Covariance and correlation
- Bayes rule and posterior probability updates
- Sensor measurement uncertainty and confidence ranges
- Inverse-variance weighted sensor fusion

### Python Practicals
| File | Purpose |
|---|---|
| `probability_distributions_day18.py` | Simulate normal and uniform distributions and inspect sigma ranges |
| `mean_variance_day18.py` | Calculate mean, population/sample variance and standard deviation |
| `covariance_day18.py` | Calculate covariance and correlation matrices |
| `bayes_sensor_day18.py` | Update obstacle probability after sensor evidence |
| `sensor_uncertainty_day18.py` | Estimate sensor mean, sample spread and standard error |
| `robot_sensor_fusion_project_day18.py` | Fuse two independent sensor estimates using inverse-variance weights |

### Verified Practical Results
- Normal simulation: sample mean -0.0102 and standard deviation 1.0063; approximately 67.85%, 95.41% and 99.67% of samples fell within 1σ, 2σ and 3σ respectively.
- Sensor readings [1.8, 2.0, 2.1, 1.9, 2.2] m: mean 2.0 m, population variance 0.02 m² and population standard deviation approximately 0.1414 m.
- Paired data covariance: 5.0; correlation approximately 0.9901.
- Bayes obstacle probability after an alert: approximately 33.33%; after no alert: approximately 1.37%.
- Noisy distance sensor readings: mean 2.001 m; sample standard deviation approximately 0.0348 m.
- Inverse-variance fusion of 2.04 m (σ=0.10 m) and 1.96 m (σ=0.20 m) produced 2.024 m with fused standard deviation approximately 0.0894 m, assuming independent unbiased measurements.

**Revision test:** 10/10.

**Environment:** NumPy 2.5.5.

**Run all Day 18 practicals from the repository root:**
```bash
source Day-01/.venv/bin/activate
for file in Day-18/*_day18.py; do python3 "$file"; done
```

**Verification:** All six scripts executed successfully, numerical assertions passed, and `python3 -m compileall -q Day-18` succeeded. The sensor readings and fusion calculations are software simulations; no physical robot hardware is controlled.
<!-- DAY18_PROGRESS_END -->

<!-- DAY19_PROGRESS_START -->
## Day 19 — Optimization Foundations

**Status:** Completed — all six Python practicals passed numerical assertions and the compile check succeeded.

### Topics
- Optimization parameters, objective functions and cost functions
- Mean Squared Error (MSE), Root Mean Squared Error (RMSE) and Mean Absolute Error (MAE)
- Analytical and numerical gradients
- Gradient descent and learning rate
- Least-squares line fitting
- Constraints and projected optimization
- Robot sensor calibration using least squares

### Python Practicals
| File | Purpose |
|---|---|
| `optimization_cost_function_day19.py` | Calculate errors, MSE, RMSE and MAE |
| `gradient_calculation_day19.py` | Compare analytical and numerical partial derivatives |
| `gradient_descent_day19.py` | Minimize a quadratic cost function iteratively |
| `least_squares_line_fit_day19.py` | Fit a line to noisy measurements using NumPy least squares |
| `constrained_optimization_day19.py` | Minimize cost while keeping a parameter within bounds |
| `robot_sensor_calibration_project_day19.py` | Calibrate a simulated distance sensor using a least-squares model |

### Verified Practical Results
- Prediction example: MSE 0.1, RMSE approximately 0.3162 and MAE 0.3.
- Analytical gradient [6, 4] matched the numerical finite-difference estimate.
- Gradient descent moved parameter w from -4 toward 3; final w approximately 2.9999 and cost approximately 9.98×10⁻⁹.
- Noisy line-fit example: slope approximately 1.9771, intercept approximately 1.0571 and MSE approximately 0.01848.
- Constrained optimization of (x - 5)² under 0 ≤ x ≤ 3 returned x = 3, the best feasible solution.
- Sensor calibration model: sensor reading ≈ 1.01393 × true distance + 0.15; a new reading of 4.20 m gave calibrated distance approximately 3.9944 m and RMSE approximately 0.03595 m.

**Revision test:** 10/10.

**Environment:** NumPy 2.5.5.

**Run all Day 19 practicals from the repository root:**
```bash
source Day-01/.venv/bin/activate
for file in Day-19/*_day19.py; do python3 "$file"; done
```

**Verification:** All six scripts executed successfully, numerical assertions passed, and `python3 -m compileall -q Day-19` succeeded. The optimization and calibration data are software simulations; no physical robot hardware is controlled.
<!-- DAY19_PROGRESS_END -->

<!-- CURRENT_COURSE_PROGRESS_START -->
## Current Course Progress

| Progress Metric | Value |
|---|---|
| Total Roadmap | 210 study days |
| Completed Study Days | 19 / 210 |
| Remaining Study Days | 191 |
| Core Days Completed | 19 / 180 |
| Core Days Remaining | 161 |
| Current Day | Day 20 |

**Learning Log:**
- Day 01: Robotics Fundamentals and Sensing — Completed
- Day 02: Computer Vision and Perception — Completed
- Day 03: Decision Making and Control — Completed
- Day 04: Kinematics and Odometry — Completed
- Day 05: Vectors and Scalars — Completed
- Day 06: Matrices and Coordinate Transformations — Completed
- Day 07: 3D Geometry and Homogeneous Transformations — Completed
- Day 08: Angles and Trigonometry — Completed
- Day 09: Trigonometry for Robot Motion — Completed
- Day 10: Coordinate Geometry — Completed
- Day 11: Vectors and Vector Operations — Completed
- Day 12: Vector Applications — Completed
- Day 13: Linear Algebra Foundations — Completed
- Day 14: Matrix Transformations — Completed
- Day 15: 3D Geometry and Rotations — Completed
- Day 16: Homogeneous Transformations — Completed
- Day 17: Calculus for Robotics — Completed
- Day 18: Probability and Statistics — Completed
- Day 19: Optimization Foundations — Completed

**Next: Day 20 — Math Integration Project: Robot Geometry Toolkit**
<!-- CURRENT_COURSE_PROGRESS_END -->

<!-- PART_01_PROGRESS_START -->
## Part 01 — Fundamentals and Mathematics

**Status: COMPLETED — 20/20 study days.**

This part builds the mathematics, geometry, sensing, perception, control and foundational robotics skills needed for later robotics modules.

### Day-wise learning log

| Day | Topic | Status |
|---|---|---|
| Day-01 | Robotics Fundamentals and Sensing | Completed |
| Day-02 | Computer Vision and Robot Perception | Completed |
| Day-03 | Decision Making and Robot Control | Completed |
| Day-04 | Robot Kinematics and Odometry | Completed |
| Day-05 | Vector Fundamentals and Motion | Completed |
| Day-06 | Matrices and 2D Coordinate Transformations | Completed |
| Day-07 | 3D Coordinate Systems and Transformations | Completed |
| Day-08 | Trigonometry and Robot Heading | Completed |
| Day-09 | Angles, Bearings and Navigation | Completed |
| Day-10 | Coordinate Geometry: Distance, Slope, Lines and Planes | Completed |
| Day-11 | Vector Operations: Dot Product and Cross Product | Completed |
| Day-12 | Vector Basis, Normalization and Projection | Completed |
| Day-13 | Matrix Operations and Multiplication | Completed |
| Day-14 | Rotation, Scaling and Homogeneous Transformations | Completed |
| Day-15 | Coordinate Frames, 3D Rotations and Quaternions | Completed |
| Day-16 | Rigid 3D Transformations and Frame Composition | Completed |
| Day-17 | Calculus for Robotics | Completed |
| Day-18 | Probability and Statistics for Robotics | Completed |
| Day-19 | Optimization Foundations and Sensor Calibration | Completed |
| Day-20 | Robot Geometry Toolkit: Integrated 2D/3D Geometry | Completed |

### Practical Python files

**Day-01**
- `kalman_filter.py`, `robot_day1.py`, `sensor_advanced.py`, `sensor_demo.py`, `sensor_fusion.py`
**Day-02**
- `color_detection_day2.py`, `color_spaces_day2.py`, `contours_day2.py`, `object_tracking_day2.py`,
  `perception_day2.py`, `robot_perception_day2.py`, `video_frames_day2.py`, `yolo_detection_day2.py`
**Day-03**
- `autonomous_robot_day3.py`, `decision_logic_advanced_day3.py`, `decision_logic_day3.py`,
  `motor_control_day3.py`, `obstacle_avoidance_day3.py`, `open_closed_loop_day3.py`,
  `p_controller_day3.py`, `robot_fsm_day3.py`
**Day-04**
- `coordinate_system_day4.py`, `differential_drive_kinematics_day4.py`,
  `kinematics_mini_project_day4.py`, `odometry_day4.py`, `robot_2d_movement_day4.py`,
  `robot_pose_day4.py`, `wheel_rpm_day4.py`
**Day-05**
- `position_distance_day5.py`, `vector_addition_day5.py`, `vector_components_day5.py`,
  `vector_magnitude_direction_day5.py`, `vector_motion_project_day5.py`, `vectors_intro_day5.py`
**Day-06**
- `coordinate_transform_day6.py`, `identity_inverse_day6.py`, `matrix_add_subtract_day6.py`,
  `matrix_fundamentals_day6.py`, `matrix_multiplication_day6.py`,
  `robot_transformation_project_day6.py`, `rotation_matrix_day6.py`
**Day-07**
- `combined_rotation_day7.py`, `coordinate_system_3d_day7.py`, `homogeneous_transform_3d_day7.py`,
  `homogeneous_translation_day7.py`, `rotation_3d_day7.py`, `translation_3d_day7.py`,
  `vector_magnitude_3d_day7.py`, `vectors_3d_day7.py`
**Day-08**
- `angle_conversion_day8.py`, `atan2_direction_day8.py`, `right_triangle_day8.py`,
  `robot_direction_simulator_day8.py`, `robot_heading_day8.py`, `robot_xy_components_day8.py`,
  `trigonometry_day8.py`
**Day-09**
- `angular_wraparound_day9.py`, `bearing_intro_day9.py`, `multiple_movement_day9.py`,
  `projection_day9.py`, `robot_motion_calculator_day9.py`, `target_navigation_day9.py`,
  `triangle_solving_day9.py`
**Day-10**
- `coordinate_points_day10.py`, `distance_2d_day10.py`, `distance_3d_day10.py`,
  `lines_planes_day10.py`, `midpoint_day10.py`, `robot_geometry_calculator_day10.py`,
  `slope_day10.py`
**Day-11**
- `cross_product_day11.py`, `dot_product_day11.py`, `robot_velocity_force_day11.py`,
  `vector_addition_day11.py`, `vector_components_day11.py`, `vector_magnitude_day11.py`,
  `vector_subtraction_day11.py`
**Day-12**
- `coordinate_basis_day12.py`, `relative_vectors_day12.py`, `robot_navigation_vectors_day12.py`,
  `vector_normalization_day12.py`, `vector_projection_day12.py`
**Day-13**
- `matrix_add_subtract_day13.py`, `matrix_dimensions_day13.py`, `matrix_multiplication_day13.py`,
  `matrix_transpose_day13.py`, `robot_wheel_matrix_day13.py`, `scalar_vector_matrix_day13.py`
**Day-14**
- `homogeneous_transform_day14.py`, `matrix_identity_inverse_day14.py`,
  `robot_world_transform_day14.py`, `rotation_matrix_day14.py`, `scaling_matrix_day14.py`,
  `transformation_composition_day14.py`
**Day-15**
- `coordinate_frames_day15.py`, `quaternion_motivation_day15.py`, `rotation_x_day15.py`,
  `rotation_y_day15.py`, `rotation_z_day15.py`, `rpy_rotation_day15.py`
**Day-16**
- `compose_transformations_day16.py`, `homogeneous_matrix_4x4_day16.py`,
  `inverse_transform_day16.py`, `rigid_transform_3d_day16.py`,
  `robot_3d_transform_project_day16.py`, `robot_frame_tree_day16.py`
**Day-17**
- `acceleration_day17.py`, `calculus_rates_day17.py`, `integration_distance_day17.py`,
  `numerical_velocity_day17.py`, `robot_motion_calculus_project_day17.py`, `signed_motion_day17.py`
**Day-18**
- `bayes_sensor_day18.py`, `covariance_day18.py`, `mean_variance_day18.py`,
  `probability_distributions_day18.py`, `robot_sensor_fusion_project_day18.py`,
  `sensor_uncertainty_day18.py`
**Day-19**
- `constrained_optimization_day19.py`, `gradient_calculation_day19.py`, `gradient_descent_day19.py`,
  `least_squares_line_fit_day19.py`, `optimization_cost_function_day19.py`,
  `robot_sensor_calibration_project_day19.py`
**Day-20**
- `examples/__init__.py`, `examples/robot_pose_and_target.py`, `robot_geometry_toolkit/__init__.py`,
  `robot_geometry_toolkit/angles.py`, `robot_geometry_toolkit/coordinates.py`,
  `robot_geometry_toolkit/pose.py`, `robot_geometry_toolkit/rotations.py`,
  `robot_geometry_toolkit/transforms.py`, `robot_geometry_toolkit/uncertainty.py`,
  `robot_geometry_toolkit/vectors.py`, `tests/test_angles.py`, `tests/test_coordinates.py`,
  `tests/test_pose.py`, `tests/test_transforms.py`, `tests/test_uncertainty.py`,
  `tests/test_vectors.py`

### Verified project results

- **Day-04 Odometry:** final pose X=0.7629 m, Y=0.1361 m, heading=22.5°.
- **Day-04 Kinematics mini project:** final pose X=2.0444 m, Y=-0.2489 m, heading=90°.
- **Day-17 Calculus:** numerical acceleration=2 m/s²; trapezoidal integration=4.5 m.
- **Day-18 Sensor fusion:** fused estimate=2.024 m, fused standard deviation=0.08944 m.
- **Day-19 Sensor calibration:** calibrated reading for 4.2 m input=3.99436 m; RMSE=0.03595 m.
- **Day-20 Geometry Toolkit:** target relative to robot=[3, 0], target distance=3.0 m, target bearing=0°.
- **Day-20 3D transform:** tool-frame point was transformed to world coordinates and recovered correctly.
- **Day-20 uncertainty:** fused sensor estimate=2.024 m.

### Day-20 validation

- Unit tests: **26/26 passed**.
- Integrated example: **ALL INTEGRATED TOOLKIT CHECKS PASSED**.
- Part-01 Python compile check: passed.
- Day-20 quiz: **9/10**.

### Environment setup

Activate the project virtual environment from the repository root:

```bash
source Part-01-Fundamentals-and-Mathematics/Day-01/.venv/bin/activate
```

Verified environment: Python 3.14.4, NumPy 2.6.0, OpenCV 5.1.0.95.

Run the Day-20 tests and integrated example:

```bash
cd Part-01-Fundamentals-and-Mathematics/Day-20
python -m unittest discover -s tests -v
python -m examples.robot_pose_and_target
```

### Quiz scores recorded

| Day | Score |
|---|---:|
| Day-13 | 9/10 |
| Day-14 | 9/10 |
| Day-15 | 8/10 |
| Day-16 | 10/10 |
| Day-17 | 8/10 |
| Day-18 | 10/10 |
| Day-19 | 10/10 |
| Day-20 | 9/10 |

**Next milestone:** Cumulative revision of Days 01–20, followed by Part 02.
<!-- PART_01_PROGRESS_END -->
