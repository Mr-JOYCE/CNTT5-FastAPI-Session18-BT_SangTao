from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..Schemas.sche_courses import WorkshopCreate, WorkshopOut
from ..Services.services_courses import create_workshop, list_workshops, get_workshop

router = APIRouter(prefix='/workshops', tags=['workshops'])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post('', response_model=WorkshopOut)
def create(w: WorkshopCreate, db: Session = Depends(get_db)):
    return create_workshop(db, w)

@router.get('', response_model=list[WorkshopOut])
def list_all(db: Session = Depends(get_db)):
    return list_workshops(db)

@router.get('/{id}', response_model=WorkshopOut)
def get_one(id: int, db: Session = Depends(get_db)):
    w = get_workshop(db, id)
    if not w:
        raise HTTPException(status_code=404, detail='workshop_not_found')
    return w
