
# DAY 2 - HSV COLOR DETECTION

import cv2
import numpy as np

# 1. Load original image
image = cv2.imread("robot_scene.png")

if image is None:
    raise FileNotFoundError("Robot image not found!")

# 2. Convert BGR to HSV
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# 3. Define BLUE color range
blue_lower = np.array([110, 100, 100])
blue_upper = np.array([130, 255, 255])

# 4. Define YELLOW color range
yellow_lower = np.array([20, 100, 100])
yellow_upper = np.array([35, 255, 255])

# 5. Create color masks
blue_mask = cv2.inRange(
    hsv, blue_lower, blue_upper
)

yellow_mask = cv2.inRange(
    hsv, yellow_lower, yellow_upper
)

# 6. Count detected pixels
blue_pixels = cv2.countNonZero(blue_mask)
yellow_pixels = cv2.countNonZero(yellow_mask)

# 7. Display results
print("BLUE PIXELS:", blue_pixels)
print("YELLOW PIXELS:", yellow_pixels)

# 8. Save masks
cv2.imwrite("blue_mask.png", blue_mask)
cv2.imwrite("yellow_mask.png", yellow_mask)

# 9. Extract detected colors
blue_objects = cv2.bitwise_and(
    image, image, mask=blue_mask
)

yellow_objects = cv2.bitwise_and(
    image, image, mask=yellow_mask
)

# 10. Save detected objects
cv2.imwrite("blue_detected.png", blue_objects)
cv2.imwrite("yellow_detected.png", yellow_objects)

print("Color Detection Completed!")
