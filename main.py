import cv2
from ultralytics import YOLO

# Load YOLO model
model = YOLO("yolov8n.pt")

# Open video
cap = cv2.VideoCapture("videos/traffic.mp4")

while True:
    ret, frame = cap.read()

    if not ret:
        break

    # Run detection
    results = model(frame)

    # Draw results
    annotated_frame = results[0].plot()

    # Show frame
    cv2.imshow("Smart Patrol AI", annotated_frame)

    # Exit on Escape key
    if cv2.waitKey(1) & 0xFF == 27:  # Escape key
        break

cap.release()
cv2.destroyAllWindows()