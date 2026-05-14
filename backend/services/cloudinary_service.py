import os
import cloudinary
import cloudinary.uploader

from dotenv import load_dotenv

load_dotenv()

cloudinary.config(
    cloud_name=os.getenv(
        "CLOUDINARY_CLOUD_NAME"
    ),
    api_key=os.getenv(
        "CLOUDINARY_API_KEY"
    ),
    api_secret=os.getenv(
        "CLOUDINARY_API_SECRET"
    ),
    secure=True
)

def upload_image(image_path):
    try:
        response = cloudinary.uploader.upload(
            image_path,
            folder="smart_patrol_ai"
        )
        return response["secure_url"]

    except Exception as e:
        print(
            f"Cloudinary Upload Error: {e}"
        )
        return None 