from pydantic import BaseModel
from typing import Optional
from enum import Enum
from datetime import datetime

class WorkshopStatus(str, Enum):
    open = 'open'
    closed = 'closed'
    started = 'started'
    cancelled = 'cancelled'

class WorkshopCreate(BaseModel):
    title: str
    description: Optional[str] = None
    maximum_participants: int = 30
    status: Optional[WorkshopStatus] = WorkshopStatus.open
    start_time: Optional[datetime] = None

class WorkshopOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    maximum_participants: int
    status: WorkshopStatus
    start_time: Optional[datetime]

    class Config:
        orm_mode = True
