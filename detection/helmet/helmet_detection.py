from ultralytics import YOLO
import math

helmet_model = YOLO("models/best.pt")


def calculate_distance(x1, y1, x2, y2):

    return math.sqrt(
        (x2 - x1) ** 2 +
        (y2 - y1) ** 2
    )


def get_riders_for_motorcycle(
    motorcycle_box,
    person_boxes,
    distance_threshold=120
):

    mx1, my1, mx2, my2 = motorcycle_box

    motorcycle_center_x = int((mx1 + mx2) / 2)
    motorcycle_center_y = int((my1 + my2) / 2)

    associated_riders = []

    for person_box in person_boxes:

        px1, py1, px2, py2 = person_box

        person_center_x = int((px1 + px2) / 2)
        person_center_y = int((py1 + py2) / 2)

        distance = calculate_distance(
            motorcycle_center_x,
            motorcycle_center_y,
            person_center_x,
            person_center_y
        )

        if (
            distance < distance_threshold
            and person_center_y < motorcycle_center_y
        ):
            associated_riders.append(person_box)

    return associated_riders


def detect_helmet_from_rider(
    frame,
    rider_box
):

    x1, y1, x2, y2 = map(int, rider_box)

    rider_crop = frame[y1:y2, x1:x2]

    if rider_crop.size == 0:
        return False

    results = helmet_model(rider_crop)[0]

    # DEBUG ONCE
    # print(results.names)

    for box in results.boxes:

        class_id = int(box.cls[0])

        confidence = float(box.conf[0])

        # Adjust if needed after checking names
        if class_id == 0 and confidence > 0.5:
            return True

    return False