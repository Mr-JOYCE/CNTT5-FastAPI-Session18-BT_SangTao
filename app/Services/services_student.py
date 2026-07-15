from sqlalchemy.orm import Session
from ..Models.students import Student
from ..Schemas.sche_student import StudentCreate

def create_student(db: Session, data: StudentCreate) -> Student:
    student = Student(student_code=data.student_code, full_name=data.full_name, email=data.email, status=data.status)
    db.add(student)
    db.commit()
    db.refresh(student)
    return student

def list_students(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Student).offset(skip).limit(limit).all()

def get_student(db: Session, student_id: int):
    return db.query(Student).filter(Student.id == student_id).first()
