from sqlalchemy.orm import Session
from sqlalchemy import func
from ..Models.enrollments import Registration, RegistrationStatus
from ..Models.students import Student
from ..Models.workshops import Workshop, WorkshopStatus

def register_student(db: Session, student_id: int, workshop_id: int):
    # check student
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        return {'error': 'student_not_found'}
    # check workshop
    workshop = db.query(Workshop).filter(Workshop.id == workshop_id).first()
    if not workshop:
        return {'error': 'workshop_not_found'}
    if workshop.status != WorkshopStatus.open:
        return {'error': 'workshop_not_open'}
    # check capacity
    count = db.query(func.count(Registration.id)).filter(Registration.workshop_id == workshop_id, Registration.status == RegistrationStatus.registered).scalar()
    if count >= workshop.maximum_participants:
        return {'error': 'workshop_full'}
    # check duplicate
    existing = db.query(Registration).filter(Registration.student_id == student_id, Registration.workshop_id == workshop_id, Registration.status == RegistrationStatus.registered).first()
    if existing:
        return {'error': 'already_registered'}
    # create registration
    reg = Registration(student_id=student_id, workshop_id=workshop_id)
    db.add(reg)
    db.commit()
    db.refresh(reg)
    return {'registration': reg}

def cancel_registration(db: Session, reg_id: int):
    reg = db.query(Registration).filter(Registration.id == reg_id).first()
    if not reg:
        return {'error': 'registration_not_found'}
    if reg.status == RegistrationStatus.cancelled:
        return {'error': 'already_cancelled'}
    reg.status = RegistrationStatus.cancelled
    db.add(reg)
    db.commit()
    db.refresh(reg)
    return {'registration': reg}

def list_workshop_students(db: Session, workshop_id: int):
    from ..Models.students import Student
    regs = db.query(Registration).filter(Registration.workshop_id == workshop_id, Registration.status == RegistrationStatus.registered).all()
    student_ids = [r.student_id for r in regs]
    return db.query(Student).filter(Student.id.in_(student_ids)).all()

def list_student_workshops(db: Session, student_id: int):
    from ..Models.workshops import Workshop
    regs = db.query(Registration).filter(Registration.student_id == student_id, Registration.status == RegistrationStatus.registered).all()
    workshop_ids = [r.workshop_id for r in regs]
    return db.query(Workshop).filter(Workshop.id.in_(workshop_ids)).all()
