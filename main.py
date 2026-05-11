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

    # Allowed vehicle classes
    allowed_classes = [2, 3, 5, 7]  # car, motorcycle, bus, truck -> YOLOv8 class IDs

    mask = [
        class_id in allowed_classes
        for class_id in detections.class_id
    ]

    detections = detections[mask]

    # Update tracker
    tracked_detections = tracker.update_with_detections(detections)

    for tracker_id in tracked_detections.tracker_id:
        print(f"Tracking Vehicle ID: {tracker_id}")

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