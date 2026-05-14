from sqlalchemy import Column, Integer, String, Float

from database import Base


class Violation(Base):
    __tablename__ = "violations"
    id = Column(Integer, primary_key=True, index=True)
    violation_type = Column(String)
    vehicle_id = Column(Integer)
    confidence = Column(Float)
    image_path = Column(String)
    license_plate = Column(String)
    timestamp = Column(String)