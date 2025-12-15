from sqlalchemy import Column, String, ARRAY, Text, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid
from app.core.database import Base


class Partner(Base):
    __tablename__ = "partners"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(Text, nullable=False)
    type = Column(String, nullable=True)  # 'pharma', 'biotech', 'investor', 'strategic'
    focus_areas = Column(ARRAY(Text), nullable=True)
    excluded_areas = Column(ARRAY(Text), nullable=True)
    geographies = Column(ARRAY(Text), nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())



