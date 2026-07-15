from sqlalchemy import Column, Integer, String, Enum
from ..database import Base
import enum

class StudentStatus(str, enum.Enum):
    active = 'active'
    inactive = 'inactive'

class Student(Base):
    __tablename__ = 'students'
    id = Column(Integer, primary_key=True, index=True)
    student_code = Column(String(50), unique=True, index=True, nullable=False)
    full_name = Column(String(200), nullable=False)
    email = Column(String(200), unique=True, index=True, nullable=False)
    status = Column(Enum(StudentStatus), default=StudentStatus.active, nullable=False)
