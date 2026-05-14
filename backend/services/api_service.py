import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("API_URL") + "/violations"

def send_violation(
    violation_type,
    vehicle_id,
    confidence,
    image_path,
    timestamp,
    license_plate
):
    payload = {
        "violation_type": violation_type,
        "vehicle_id": vehicle_id,
        "confidence": confidence,
        "image_path": image_path,
        "timestamp": timestamp,
        "license_plate": license_plate
    }
    try:
        response = requests.post(
            API_URL,
            json=payload
        )
        print(
            f"Backend Response: "
            f"{response.status_code}"
        )
    except Exception as e:
        print(
            f"Backend Logging Failed: {e}"
        )