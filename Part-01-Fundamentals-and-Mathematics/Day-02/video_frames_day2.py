import cv2

# Video ni settings
frame_width = 500
frame_height = 300
fps = 2

# Video Writer create karo
fourcc = cv2.VideoWriter_fourcc(*"MJPG")

writer = cv2.VideoWriter(
    "tracking_demo.avi",
    fourcc,
    fps,
    (frame_width, frame_height)
)

if not writer.isOpened():
    raise RuntimeError("Video writer could not be opened")

# 9 tracking images ne video ma add karo
for frame_number in range(1, 10):

    filename = f"tracking_frame_{frame_number:02d}.png"

    frame = cv2.imread(filename)

    if frame is None:
        raise FileNotFoundError(f"Image not found: {filename}")

    writer.write(frame)

    print(f"Added Frame {frame_number} to video")

# Video save karo
writer.release()

print("\nVideo Created Successfully!")

# Have created video read karo
cap = cv2.VideoCapture("tracking_demo.avi")

if not cap.isOpened():
    raise RuntimeError("Could not open video")

# Video ni information
video_fps = cap.get(cv2.CAP_PROP_FPS)
video_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
video_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

print("\nVIDEO INFORMATION")
print("FPS:", video_fps)
print("Width:", video_width)
print("Height:", video_height)
print("Total Frames:", total_frames)

# Ek pachhi ek frame read karo
frame_count = 0

while True:

    success, frame = cap.read()

    if not success:
        break

    frame_count += 1

    print(
        f"Frame {frame_count} read successfully",
        "Shape:", frame.shape
    )

# Video close karo
cap.release()

print("\nVideo Reading Completed!")
