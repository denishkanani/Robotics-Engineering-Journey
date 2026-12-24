
# DAY 2 - CONTOURS AND BOUNDING BOXES

import cv2
import numpy as np

# 1. Load original image
image = cv2.imread("robot_scene.png")

if image is None:
    raise FileNotFoundError("Robot image not found!")

# 2. Convert image to HSV
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# 3. Define color ranges
blue_lower = np.array([110, 100, 100])
blue_upper = np.array([130, 255, 255])

yellow_lower = np.array([20, 100, 100])
yellow_upper = np.array([35, 255, 255])

# 4. Create masks
blue_mask = cv2.inRange(hsv, blue_lower, blue_upper)
yellow_mask = cv2.inRange(hsv, yellow_lower, yellow_upper)

# 5. Create output image copy
output = image.copy()


# 6. Function to detect objects
def detect_objects(mask, label, box_color):

    contours, hierarchy = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    detected_count = 0

    print("\n", label, "OBJECTS")

    # 7. Process each contour
    for contour in contours:

        area = cv2.contourArea(contour)

        # Ignore very small noise
        if area < 100:
            continue

        detected_count += 1

        # 8. Get bounding box
        x, y, w, h = cv2.boundingRect(contour)

        # 9. Calculate center
        center_x = x + w // 2
        center_y = y + h // 2

        # 10. Draw rectangle
        cv2.rectangle(
            output,
            (x, y),
            (x + w, y + h),
            box_color,
            2
        )

        # 11. Add object label
        cv2.putText(
            output,
            label,
            (x, max(y - 10, 20)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            box_color,
            2
        )

        # 12. Display information
        print("Object:", detected_count)
        print("Area:", area)
        print("Position:", x, y)
        print("Width:", w)
        print("Height:", h)
        print("Center:", center_x, center_y)

    print("Total", label, "objects:", detected_count)


# 13. Detect Blue objects
detect_objects(blue_mask, "BLUE", (0, 255, 0))

# 14. Detect Yellow objects
detect_objects(yellow_mask, "YELLOW", (255, 0, 255))

# 15. Save final output
cv2.imwrite("robot_objects_detected.png", output)

print("\nObject Detection Completed!")
