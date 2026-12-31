from ultralytics import YOLO

# Model nu naam
model_name = "yolo26n.pt"

# Official sample image
image_url = "https://ultralytics.com/images/bus.jpg"

# Load pretrained YOLO model
print("Loading YOLO26 Nano model...")
model = YOLO(model_name)

print("Model loaded successfully!")

# Run object detection
results = model.predict(
    source=image_url,
    imgsz=320,
    conf=0.25,
    device="cpu",
    save=True,
    project="yolo_outputs",
    name="first_detection",
    exist_ok=True
)

# Read detection results
print("\nOBJECT DETECTION RESULTS")

for result in results:

    if result.boxes is None or len(result.boxes) == 0:
        print("No objects detected")
        continue

    for object_number, box in enumerate(result.boxes, start=1):

        # Object class
        class_id = int(box.cls[0].item())
        class_name = result.names[class_id]

        # Confidence score
        confidence = float(box.conf[0].item())

        # Bounding box coordinates
        x1, y1, x2, y2 = box.xyxy[0].tolist()

        print(f"\nObject: {object_number}")
        print("Class:", class_name)
        print("Confidence:", round(confidence * 100, 2), "%")
        print(
            "Bounding Box:",
            round(x1, 1),
            round(y1, 1),
            round(x2, 1),
            round(y2, 1)
        )

print("\nYOLO Detection Completed!")
print("Saved folder: yolo_outputs/first_detection/")
