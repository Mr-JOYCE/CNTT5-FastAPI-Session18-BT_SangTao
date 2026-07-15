from pydantic import BaseModel, EmailStr
from typing import Optional
from enum import Enum

class StudentStatus(str, Enum):
    active = 'active'
    inactive = 'inactive'

class StudentCreate(BaseModel):
    student_code: str
    full_name: str
    email: EmailStr
    status: Optional[StudentStatus] = StudentStatus.active

class StudentOut(BaseModel):
    id: int
    student_code: str
    full_name: str
    email: EmailStr
    status: StudentStatus

    class Config:
        orm_mode = True
