from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..Schemas.sche_enrollment import RegistrationCreate, RegistrationOut
from ..Services.services_enrollment import register_student, cancel_registration, list_workshop_students, list_student_workshops

router = APIRouter(prefix='/registrations', tags=['registrations'])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post('', response_model=RegistrationOut)
def create(r: RegistrationCreate, db: Session = Depends(get_db)):
    res = register_student(db, r.student_id, r.workshop_id)
    if 'error' in res:
        raise HTTPException(status_code=400, detail=res['error'])
    return res['registration']

@router.delete('/{id}')
def cancel(id: int, db: Session = Depends(get_db)):
    res = cancel_registration(db, id)
    if 'error' in res:
        raise HTTPException(status_code=400, detail=res['error'])
    return {'detail': 'cancelled'}

@router.get('/workshop/{workshop_id}/students')
def students_of_workshop(workshop_id: int, db: Session = Depends(get_db)):
    return list_workshop_students(db, workshop_id)

@router.get('/student/{student_id}/workshops')
def workshops_of_student(student_id: int, db: Session = Depends(get_db)):
    return list_student_workshops(db, student_id)
