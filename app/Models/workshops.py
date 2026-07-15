from sqlalchemy import Column, Integer, String, Text, Enum, DateTime
from ..database import Base
import enum
from datetime import datetime

class WorkshopStatus(str, enum.Enum):
    open = 'open'
    closed = 'closed'
    started = 'started'
    cancelled = 'cancelled'

class Workshop(Base):
    __tablename__ = 'workshops'
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text)
    maximum_participants = Column(Integer, nullable=False, default=30)
    status = Column(Enum(WorkshopStatus), default=WorkshopStatus.open, nullable=False)
    start_time = Column(DateTime, default=datetime.now(), nullable=True)
