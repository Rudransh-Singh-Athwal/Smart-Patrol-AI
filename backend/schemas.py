from pydantic import BaseModel


class ViolationCreate(BaseModel):
    violation_type: str
    vehicle_id: int
    confidence: float
    image_path: str
    license_plate: str
    timestamp: str