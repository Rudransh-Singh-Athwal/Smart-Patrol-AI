import cv2
import numpy as np

# Example lane polygons
LEFT_LANE = np.array([
    [0, 720],
    [600, 400],
    [850, 400],
    [400, 720]
])

RIGHT_LANE = np.array([
    [850, 400],
    [1280, 720],
    [900, 720],
    [600, 400]
])


def draw_lanes(frame):

    cv2.polylines(
        frame,
        [LEFT_LANE],
        isClosed=True,
        color=(255, 0, 0),
        thickness=3
    )

    cv2.polylines(
        frame,
        [RIGHT_LANE],
        isClosed=True,
        color=(0, 255, 0),
        thickness=3
    )


def get_lane(x, y):

    left = cv2.pointPolygonTest(
        LEFT_LANE,
        (x, y),
        False
    )

    right = cv2.pointPolygonTest(
        RIGHT_LANE,
        (x, y),
        False
    )

    if left >= 0:
        return "LEFT"

    if right >= 0:
        return "RIGHT"

    return "UNKNOWN"