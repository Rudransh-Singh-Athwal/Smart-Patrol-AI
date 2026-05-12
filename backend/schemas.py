from pydantic import BaseModel


class ViolationCreate(BaseModel):

    violation_type: str

    vehicle_id: int

    confidence: float

    image_path: str

    timestamp: str