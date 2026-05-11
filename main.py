import cv2
from ultralytics import YOLO
import supervision as sv

# Load model
model = YOLO("yolov8n.pt")

# Open video
cap = cv2.VideoCapture("videos/traffic.mp4")

# Initialize tracker
tracker = sv.ByteTrack()

# Annotators
box_annotator = sv.BoxAnnotator()
label_annotator = sv.LabelAnnotator()

while True:
    ret, frame = cap.read()

    if not ret:
        break

    # Run YOLO
    results = model(frame)[0]

    # Convert detections
    detections = sv.Detections.from_ultralytics(results)

    # Update tracker
    tracked_detections = tracker.update_with_detections(detections)

    # Create labels
    labels = []

    for tracker_id, class_id in zip(
        tracked_detections.tracker_id,
        tracked_detections.class_id
    ):
        class_name = model.model.names[class_id]
        labels.append(f"{class_name} #{tracker_id}")

    # Annotate frame
    annotated_frame = box_annotator.annotate(
        scene=frame,
        detections=tracked_detections
    )

    annotated_frame = label_annotator.annotate(
        scene=annotated_frame,
        detections=tracked_detections,
        labels=labels
    )

    # Show frame
    cv2.imshow("Smart Patrol AI", annotated_frame)

    # Exit on Escape key
    if cv2.waitKey(1) & 0xFF == 27:  # Escape key
        break

cap.release()
cv2.destroyAllWindows()