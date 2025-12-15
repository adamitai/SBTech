from sqlalchemy import Column, String, ARRAY, Text, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid
from app.core.database import Base


class Company(Base):
    __tablename__ = "companies"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(Text, nullable=False)
    sector = Column(Text, nullable=True)
    indication = Column(Text, nullable=True)
    modality = Column(Text, nullable=True)
    stage = Column(Text, nullable=True)
    hq_country = Column(Text, nullable=True)
    size = Column(Text, nullable=True)
    revenue_range = Column(Text, nullable=True)
    public_private = Column(Text, nullable=True)
    tags = Column(ARRAY(Text), nullable=True)
    website = Column(Text, nullable=True)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())



