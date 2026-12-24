
# DAY 2 - COMPUTER VISION
# First Robot Vision Image

import cv2
import numpy as np

# 1. Create image
# Height = 400, Width = 500, Channels = 3
image = np.zeros((400, 500, 3), dtype=np.uint8)

# 2. Background (BGR)
image[:] = (30, 30, 30)

# 3. Blue Rectangle
cv2.rectangle(
    image, (40, 50), (170, 200),
    (255, 0, 0), -1
)

# 4. Red Circle
cv2.circle(
    image, (280, 125), 70,
    (0, 0, 255), -1
)

# 5. Yellow Circle
cv2.circle(
    image, (280, 270), 70,
    (0, 255, 255), -1
)

# 6. Add Text
cv2.putText(
    image,
    "MY FIRST AI ROBOT",
    (35, 380),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.8,
    (255, 255, 255),
    2
)

# 7. Save Image
success = cv2.imwrite("robot_scene.png", image)

if not success:
    raise RuntimeError("Image could not be saved!")

# 8. Read Image
loaded_image = cv2.imread("robot_scene.png")

if loaded_image is None:
    raise FileNotFoundError("Image could not be loaded!")

# 9. Image Information
height, width, channels = loaded_image.shape

print("Image loaded successfully!")
print("Height:", height)
print("Width:", width)
print("Channels:", channels)
print("Data Type:", loaded_image.dtype)

# 10. Read Pixel Values
print("Blue Box:", loaded_image[100, 100].tolist())
print("Red Circle:", loaded_image[125, 280].tolist())
print("Yellow Circle:", loaded_image[270, 280].tolist())
print("Background:", loaded_image[10, 10].tolist())
