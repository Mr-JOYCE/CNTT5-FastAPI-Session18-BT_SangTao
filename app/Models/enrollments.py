from sqlalchemy import Column, Integer, ForeignKey, DateTime, Enum, UniqueConstraint
from ..database import Base
import enum
from datetime import datetime

class RegistrationStatus(str, enum.Enum):
    registered = 'registered'
    cancelled = 'cancelled'

class Registration(Base):
    __tablename__ = 'registrations'
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey('students.id', ondelete='CASCADE'), nullable=False)
    workshop_id = Column(Integer, ForeignKey('workshops.id', ondelete='CASCADE'), nullable=False)
    registered_at = Column(DateTime, default=datetime.now(), nullable=False)
    status = Column(Enum(RegistrationStatus), default=RegistrationStatus.registered, nullable=False)

    __table_args__ = (
        UniqueConstraint('student_id', 'workshop_id', name='uq_student_workshop'),
    )
