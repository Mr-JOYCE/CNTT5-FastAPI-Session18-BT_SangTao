from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..Schemas.sche_student import StudentCreate, StudentOut
from ..Services.services_student import create_student, list_students, get_student
from ..Models.students import Student

router = APIRouter(prefix='/students', tags=['students'])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post('', response_model=StudentOut)
def create(s: StudentCreate, db: Session = Depends(get_db)):
    # basic uniqueness checks
    if db.query(Student).filter((Student.student_code == s.student_code) | (Student.email == s.email)).first():
        raise HTTPException(status_code=400, detail='student_code_or_email_exists')
    student = create_student(db, s)
    return student

@router.get('', response_model=list[StudentOut])
def list_all(db: Session = Depends(get_db)):
    return list_students(db)
