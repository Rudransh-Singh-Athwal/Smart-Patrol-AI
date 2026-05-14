from fastapi import APIRouter, Depends
from websocket_manager import manager
from sqlalchemy.orm import Session
from database import SessionLocal
import models
import schemas

router = APIRouter()


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


@router.post("/violations")

async def create_violation(
    violation: schemas.ViolationCreate,
    db: Session = Depends(get_db)
):

    db_violation = models.Violation(
        violation_type=violation.violation_type,
        vehicle_id=violation.vehicle_id,
        confidence=violation.confidence,
        image_path=violation.image_path,
        license_plate=violation.license_plate,
        timestamp=violation.timestamp
    )

    db.add(db_violation)
    db.commit()
    db.refresh(db_violation)
    await manager.broadcast({
        "id": db_violation.id,
        "violation_type": db_violation.violation_type,
        "vehicle_id": db_violation.vehicle_id,
        "confidence": db_violation.confidence,
        "image_path": db_violation.image_path,
        "license_plate": db_violation.license_plate,
        "timestamp": db_violation.timestamp
    })
    return db_violation


@router.get("/violations")

def get_violations(
    db: Session = Depends(get_db)
):

    return db.query(models.Violation).all()