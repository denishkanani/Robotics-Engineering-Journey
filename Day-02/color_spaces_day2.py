
# DAY 2 - GRAYSCALE AND HSV

import cv2
import numpy as np

# 1. Load original image
image = cv2.imread("robot_scene.png")

# 2. Check image
if image is None:
    raise FileNotFoundError("Robot image not found!")

# 3. Convert BGR to Grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# 4. Convert BGR to HSV
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# 5. Save Grayscale image
cv2.imwrite("robot_scene_gray.png", gray)

# 6. Read image dimensions
print("Original Shape:", image.shape)
print("Grayscale Shape:", gray.shape)
print("HSV Shape:", hsv.shape)

# 7. Read pixel values

# Blue Box
print("\nBLUE BOX")
print("BGR:", image[100, 100].tolist())
print("Gray:", int(gray[100, 100]))
print("HSV:", hsv[100, 100].tolist())

# Red Circle
print("\nRED CIRCLE")
print("BGR:", image[125, 280].tolist())
print("Gray:", int(gray[125, 280]))
print("HSV:", hsv[125, 280].tolist())

# Yellow Circle
print("\nYELLOW CIRCLE")
print("BGR:", image[270, 280].tolist())
print("Gray:", int(gray[270, 280]))
print("HSV:", hsv[270, 280].tolist())

print("\nImage Processing Completed!")
