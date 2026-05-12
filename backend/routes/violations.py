from fastapi import APIRouter, Depends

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

def create_violation(
    violation: schemas.ViolationCreate,
    db: Session = Depends(get_db)
):

    db_violation = models.Violation(

        violation_type=violation.violation_type,

        vehicle_id=violation.vehicle_id,

        confidence=violation.confidence,

        image_path=violation.image_path,

        timestamp=violation.timestamp
    )

    db.add(db_violation)

    db.commit()

    db.refresh(db_violation)

    return db_violation


@router.get("/violations")

def get_violations(
    db: Session = Depends(get_db)
):

    return db.query(models.Violation).all()