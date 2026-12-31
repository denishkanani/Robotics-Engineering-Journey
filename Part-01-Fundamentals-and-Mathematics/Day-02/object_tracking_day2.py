import cv2
import numpy as np

# Frame size
frame_height = 300
frame_width = 500

# Yellow color range in HSV
yellow_lower = np.array([20, 100, 100])
yellow_upper = np.array([35, 255, 255])

# Previous frame ma object nu center
previous_center = None

# Create 9 moving frames
for frame_number, object_x in enumerate(range(80, 401, 40), start=1):

    # Empty frame create karo
    frame = np.zeros(
        (frame_height, frame_width, 3),
        dtype=np.uint8
    )

    # Background color
    frame[:] = (30, 30, 30)

    # Moving yellow circle
    cv2.circle(
        frame,
        (object_x, 150),
        25,
        (0, 255, 255),
        -1
    )

    # Convert BGR to HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Detect yellow color
    mask = cv2.inRange(
        hsv,
        yellow_lower,
        yellow_upper
    )

    # Find contours
    contours, hierarchy = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    if len(contours) == 0:
        print("Object not detected")
        continue

    # Find largest contour
    largest_contour = max(
        contours,
        key=cv2.contourArea
    )

    # Find bounding box
    x, y, w, h = cv2.boundingRect(largest_contour)

    # Find center
    center = (x + w // 2, y + h // 2)

    # Calculate movement
    if previous_center is None:
        movement = "FIRST DETECTION"

    else:
        dx = center[0] - previous_center[0]
        dy = center[1] - previous_center[1]

        if dx > 0:
            direction = "RIGHT"
        elif dx < 0:
            direction = "LEFT"
        else:
            direction = "NO HORIZONTAL MOVEMENT"

        movement = f"{direction}, dx={dx}, dy={dy}"

        # Draw tracking line
        cv2.line(
            frame,
            previous_center,
            center,
            (255, 255, 255),
            2
        )

    # Draw bounding box
    cv2.rectangle(
        frame,
        (x, y),
        (x + w, y + h),
        (0, 255, 0),
        2
    )

    # Draw center point
    cv2.circle(
        frame,
        center,
        4,
        (255, 0, 0),
        -1
    )

    # Add frame number
    cv2.putText(
        frame,
        f"Frame {frame_number}",
        (10, 25),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    # Save frame image
    cv2.imwrite(
        f"tracking_frame_{frame_number:02d}.png",
        frame
    )

    print(
        f"Frame {frame_number}: "
        f"Center={center}, Movement={movement}"
    )

    # Save current center for next frame
    previous_center = center

print("\nObject Tracking Simulation Completed!")
