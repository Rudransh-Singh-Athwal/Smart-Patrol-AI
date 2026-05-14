import os
import cv2
from ultralytics import YOLO
import supervision as sv
from backend.services.api_service import send_violation
from detection.signal.red_light import (
    is_red_light,
    set_signal_state,
    get_signal_state,
    RED,
    GREEN
)
from detection.violations.red_light_violation import (
    check_red_light_violation
)
from datetime import datetime
from detection.lane.lane_detection import (
    draw_lanes,
    get_lane
)
from detection.violations.wrong_lane_violation import (
    check_wrong_lane_violation
)
from detection.helmet.helmet_detection import (
    get_riders_for_motorcycle,
    detect_helmet_from_rider
)
from detection.violations.helmet_violation import (
    check_triple_riding,
    check_helmet_violation
)
from detection.ocr.license_plate_ocr import (
    extract_license_plate_text
)
from backend.services.cloudinary_service import (
    upload_image
)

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
    frame_height = frame.shape[0]
    STOP_LINE_Y = int(frame_height * 0.75)

    if not ret:
        break

    # Run YOLO
    results = model(frame)[0]

    # Convert detections
    detections = sv.Detections.from_ultralytics(results)

    # Allowed vehicle classes
    allowed_classes = [0, 2, 3, 5, 7]  # person, car, motorcycle, bus, truck -> YOLOv8 class IDs

    mask = [
        class_id in allowed_classes
        for class_id in detections.class_id
    ]

    detections = detections[mask]

    person_boxes = []
    motorcycle_data = []

    for i in range(len(detections.xyxy)):

        class_id = detections.class_id[i]

        box = detections.xyxy[i]

        # Person
        if class_id == 0:
            person_boxes.append(box)

        # Motorcycle
        elif class_id == 3:
            motorcycle_data.append(box)

    # Update tracker
    tracked_detections = tracker.update_with_detections(detections)

    for i in range(len(tracked_detections.xyxy)):

        tracker_id = tracked_detections.tracker_id[i]

        x1, y1, x2, y2 = tracked_detections.xyxy[i]

        center_x = int((x1 + x2) / 2)
        center_y = int((y1 + y2) / 2)

        lane_name = get_lane(center_x, center_y)

        wrong_lane = check_wrong_lane_violation(
            tracker_id,
            lane_name
        )

        if wrong_lane:

            print(
                f"WRONG LANE VIOLATION "
                f"by Vehicle ID {tracker_id}"
            )

            violation_frame = frame.copy()

            cv2.rectangle(
                violation_frame,
                (int(x1), int(y1)),
                (int(x2), int(y2)),
                (255, 0, 255),
                4
            )

            cv2.putText(
                violation_frame,
                "WRONG LANE VIOLATION",
                (int(x1), int(y1) - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 0, 255),
                2
            )

            timestamp = datetime.now().strftime(
                "%Y%m%d_%H%M%S"
            )

            wrong_lane_path = (
                f"evidence/full_frames/"
                f"wrong_lane_{tracker_id}_{timestamp}.jpg"
            )

            cv2.imwrite(
                wrong_lane_path,
                violation_frame
            )

            cloudinary_url = upload_image(
                wrong_lane_path
            )

            print(
                f"Cloudinary URL: "
                f"{cloudinary_url}"
            )

            if cloudinary_url:
                os.remove(wrong_lane_path)

            send_violation(
                violation_type="WRONG_LANE",
                vehicle_id=int(tracker_id),
                confidence=0.91,
                image_path=cloudinary_url,
                timestamp=timestamp,
                license_plate=license_plate_text
            )

        violation = check_red_light_violation(
            tracker_id=tracker_id,
            vehicle_center_y=center_y,
            stop_line_y=STOP_LINE_Y,
            is_red=is_red_light()
        )

        if violation:

            print(f"RED LIGHT VIOLATION by Vehicle ID {tracker_id}")

            violation_frame = frame.copy()

            # Draw red violation box
            cv2.rectangle(
                violation_frame,
                (int(x1), int(y1)),
                (int(x2), int(y2)),
                (0, 0, 255),
                4
            )

            # Add violation label
            cv2.putText(
                violation_frame,
                f"RED LIGHT VIOLATION ID {tracker_id}",
                (int(x1), int(y1) - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 0, 255),
                2
            )

            # Draw stop line
            cv2.line(
                violation_frame,
                (0, STOP_LINE_Y),
                (frame.shape[1], STOP_LINE_Y),
                (0, 0, 255),
                4
            )

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            # Save full evidence frame
            full_frame_path = (
                f"evidence/full_frames/vehicle_{tracker_id}_{timestamp}.jpg"
            )

            cv2.imwrite(
                full_frame_path,
                violation_frame
            )

            cloudinary_url = upload_image(
                full_frame_path
            )

            print(
                f"Cloudinary URL: "
                f"{cloudinary_url}"
            )

            if cloudinary_url:
                os.remove(full_frame_path)

            # Crop violating vehicle
            height, width = frame.shape[:2]

            x1_crop = max(0, int(x1))
            y1_crop = max(0, int(y1))
            x2_crop = min(width, int(x2))
            y2_crop = min(height, int(y2))

            cropped_vehicle = frame[
                y1_crop:y2_crop,
                x1_crop:x2_crop
            ]

            license_plate_text = extract_license_plate_text(
                    cropped_vehicle
            )

            print(
                f"Detected Plate: "
                f"{license_plate_text}"
            )

            # Save cropped vehicle
            cropped_path = (
                f"evidence/cropped_vehicles/"
                f"vehicle_{tracker_id}_{timestamp}.jpg"
            )

            cv2.imwrite(
                cropped_path,
                cropped_vehicle
            )

            cloudinary_url = upload_image(
                cropped_path
            )

            print(
                f"Cloudinary URL: "
                f"{cloudinary_url}"
            )

            if cloudinary_url:
                os.remove(cropped_path)

            print(f"Saved full frame: {full_frame_path}")
            print(f"Saved cropped vehicle: {cropped_path}")

            send_violation(
                violation_type="RED_LIGHT",
                vehicle_id=int(tracker_id),
                confidence=0.95,
                image_path=cloudinary_url,
                timestamp=timestamp,
                license_plate=license_plate_text
            )

    for tracker_id in tracked_detections.tracker_id:
        print(f"Tracking Vehicle ID: {tracker_id}")

    # Create labels
    labels = []

    for i in range(len(tracked_detections.xyxy)):

        tracker_id = tracked_detections.tracker_id[i]

        class_id = tracked_detections.class_id[i]

        x1, y1, x2, y2 = tracked_detections.xyxy[i]

        center_x = int((x1 + x2) / 2)
        center_y = int((y1 + y2) / 2)

        lane_name = get_lane(center_x, center_y)

        class_name = model.model.names[class_id]

        # =========================
        # MOTORCYCLE RIDER ANALYSIS
        # =========================
        if class_id == 3:

            riders = get_riders_for_motorcycle(
                (x1, y1, x2, y2),
                person_boxes
            )

            unique_riders = []

            for rider in riders:

                rx1, ry1, rx2, ry2 = rider

                duplicate = False

                for existing in unique_riders:

                    ex1, ey1, ex2, ey2 = existing

                    distance = abs(rx1 - ex1) + abs(ry1 - ey1)

                    if distance < 40:
                        duplicate = True
                        break

                if not duplicate:
                    unique_riders.append(rider)

            rider_count = len(unique_riders)
            
            helmet_detected = True

            for rider_box in unique_riders:
                has_helmet = detect_helmet_from_rider(
                    frame,
                    rider_box
                )

                if not has_helmet:

                    helmet_detected = False
                    break

            # Triple riding check
            triple_riding = check_triple_riding(
                tracker_id,
                rider_count
            )

            if triple_riding:

                print(
                    f"TRIPLE RIDING VIOLATION "
                    f"by Vehicle ID {tracker_id}"
                )

                violation_frame = frame.copy()

                cv2.rectangle(
                    violation_frame,
                    (int(x1), int(y1)),
                    (int(x2), int(y2)),
                    (0, 165, 255),
                    4
                )

                cv2.putText(
                    violation_frame,
                    "TRIPLE RIDING",
                    (int(x1), int(y1) - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 165, 255),
                    2
                )

                timestamp = datetime.now().strftime(
                    "%Y%m%d_%H%M%S"
                )

                triple_riding_path = (
                    f"evidence/full_frames/"
                    f"triple_riding_{tracker_id}_{timestamp}.jpg"
                )

                cv2.imwrite(
                    triple_riding_path,
                    violation_frame
                )

                cloudinary_url = upload_image(triple_riding_path)

                print(f"Cloudinary URL: {cloudinary_url}")

                if cloudinary_url:
                    os.remove(triple_riding_path)

                send_violation(
                    violation_type="TRIPLE_RIDING",
                    vehicle_id=int(tracker_id),
                    confidence=0.93,
                    image_path=cloudinary_url,
                    timestamp=timestamp,
                    license_plate=license_plate_text
                )

            helmet_violation = check_helmet_violation(
            tracker_id,
            helmet_detected
            )

            if helmet_violation:

                print(
                    f"HELMET VIOLATION "
                    f"by Vehicle ID {tracker_id}"
                )

                violation_frame = frame.copy()

                cv2.rectangle(
                    violation_frame,
                    (int(x1), int(y1)),
                    (int(x2), int(y2)),
                    (0, 255, 255),
                    4
                )

                cv2.putText(
                    violation_frame,
                    "NO HELMET",
                    (int(x1), int(y1) - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 255, 255),
                    2
                )

                timestamp = datetime.now().strftime(
                    "%Y%m%d_%H%M%S"
                )

                helmet_path = (
                    f"evidence/full_frames/"
                    f"helmet_violation_{tracker_id}_{timestamp}.jpg"
                )

                cv2.imwrite(
                    helmet_path,
                    violation_frame
                )

                cloudinary_url = upload_image(helmet_path)

                print(f"Cloudinary URL: {cloudinary_url}")

                if cloudinary_url:
                    os.remove(helmet_path)

                send_violation(
                    violation_type="NO_HELMET",
                    vehicle_id=int(tracker_id),
                    confidence=0.90,
                    image_path=cloudinary_url,
                    timestamp=timestamp,
                    license_plate=license_plate_text
                )

        label = (
            f"{class_name} "
            f"#{tracker_id} | "
            f"{lane_name}"
        )

        if class_id == 3:
            helmet_status = (
                "Helmet"
                if helmet_detected
                else "No Helmet"
            )

            label += (
                f" | Riders: {rider_count}"
                f" | {helmet_status}"
            )
        else:
            rider_count = 0

        labels.append(label)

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

    draw_lanes(annotated_frame)

    cv2.line(
    annotated_frame,
    (0, STOP_LINE_Y),
    (frame.shape[1], STOP_LINE_Y),
    (0, 0, 255),
    4
    )

    cv2.putText(
        annotated_frame,
        "STOP LINE",
        (20, STOP_LINE_Y - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 0, 255),
        2
    )

    signal_color = (0, 0, 255) if is_red_light() else (0, 255, 0)

    cv2.putText(
        annotated_frame,
        f"SIGNAL: {get_signal_state()}",
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        signal_color,
        3
    )

    # Show frame
    cv2.imshow("Smart Patrol AI", annotated_frame)

    cv2.line(
    annotated_frame,
    (0, STOP_LINE_Y),
    (frame.shape[1], STOP_LINE_Y),
    (0, 0, 255),
    3
    )

    key = cv2.waitKey(1) & 0xFF

    # Quit
    if key == ord("q"):
        break

    # Red signal
    elif key == ord("r"):
        set_signal_state(RED)
        print("Signal changed to RED")

    # Green signal
    elif key == ord("g"):
        set_signal_state(GREEN)
        print("Signal changed to GREEN")

cap.release()
cv2.destroyAllWindows()