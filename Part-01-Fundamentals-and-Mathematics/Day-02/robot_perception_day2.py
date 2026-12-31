from ultralytics import YOLO
from collections import Counter
from pathlib import Path
import cv2

# Input image check
image_path = Path("bus.jpg")

if not image_path.is_file():
    raise FileNotFoundError("bus.jpg not found")

# Load pretrained YOLO model
print("Loading Robot Vision Model...")

model = YOLO("yolo26n.pt")

# Run object detection
results = model.predict(
    source=str(image_path),
    imgsz=320,
    conf=0.25,
    device="cpu",
    verbose=False
)

result = results[0]

# Count detected objects
object_counts = Counter()

if result.boxes is not None:

    for box in result.boxes:

        class_id = int(box.cls[0].item())
        class_name = result.names[class_id]

        object_counts[class_name] += 1

# Display detection summary
print("\nROBOT VISION REPORT")

if object_counts:

    for name, count in sorted(object_counts.items()):
        print(f"{name}: {count}")

else:
    print("No objects detected")

# Basic simulated robot awareness
print("\nROBOT AWARENESS")

if object_counts.get("person", 0) > 0:

    print("PERSON DETECTED")
    print("Robot should use caution.")

if object_counts.get("bus", 0) > 0:

    print("LARGE VEHICLE DETECTED")
    print("Potential obstacle in the scene.")

if not object_counts:

    print("No target detected. Continue sensing.")

# Draw detection boxes
annotated_image = result.plot()

# Save output image
output_path = "robot_perception_output.jpg"

saved = cv2.imwrite(output_path, annotated_image)

if not saved:
    raise RuntimeError("Could not save output image")

print("\nRobot Perception Completed!")
print("Output:", output_path)
