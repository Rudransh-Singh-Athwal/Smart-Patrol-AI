import cv2
import easyocr
import re

# Initialize OCR reader
reader = easyocr.Reader(['en'])


def preprocess_plate_image(image):

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    gray = cv2.bilateralFilter(
        gray,
        11,
        17,
        17
    )

    _, thresh = cv2.threshold(
        gray,
        150,
        255,
        cv2.THRESH_BINARY
    )

    return thresh


def extract_license_plate_text(image):

    try:

        processed = preprocess_plate_image(image)

        results = reader.readtext(
            processed
        )

        detected_text = ""

        for result in results:

            text = result[1]

            detected_text += text + " "

        detected_text = detected_text.strip()

        # Remove unwanted symbols
        detected_text = re.sub(
            r'[^A-Z0-9 ]',
            '',
            detected_text.upper()
        )

        return detected_text

    except Exception as e:

        print(f"OCR Error: {e}")

        return "UNKNOWN"