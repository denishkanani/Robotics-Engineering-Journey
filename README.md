# Robotics Engineering Journey

My practical learning journey towards becoming
an AI Robotics Engineer.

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
