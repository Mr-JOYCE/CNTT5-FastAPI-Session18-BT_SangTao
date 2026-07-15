from sqlalchemy.orm import Session
from ..Models.workshops import Workshop
from ..Schemas.sche_courses import WorkshopCreate

def create_workshop(db: Session, data: WorkshopCreate) -> Workshop:
    w = Workshop(title=data.title, description=data.description, maximum_participants=data.maximum_participants, status=data.status, start_time=data.start_time)
    db.add(w)
    db.commit()
    db.refresh(w)
    return w

def list_workshops(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Workshop).offset(skip).limit(limit).all()

def get_workshop(db: Session, workshop_id: int):
    return db.query(Workshop).filter(Workshop.id == workshop_id).first()
