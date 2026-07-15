from pydantic import BaseModel
from typing import Optional
from enum import Enum

class RegistrationStatus(str, Enum):
    registered = 'registered'
    cancelled = 'cancelled'

class RegistrationCreate(BaseModel):
    student_id: int
    workshop_id: int

class RegistrationOut(BaseModel):
    id: int
    student_id: int
    workshop_id: int
    status: RegistrationStatus

    class Config:
        orm_mode = True
