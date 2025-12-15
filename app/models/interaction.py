from sqlalchemy import Column, String, Numeric, Text, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid
from app.core.database import Base


class Interaction(Base):
    __tablename__ = "interactions"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    partner_id = Column(UUID(as_uuid=True), ForeignKey("partners.id", ondelete="CASCADE"), nullable=False)
    company_id = Column(UUID(as_uuid=True), ForeignKey("companies.id", ondelete="CASCADE"), nullable=True)
    person_id = Column(UUID(as_uuid=True), ForeignKey("people.id"), nullable=True)
    channel = Column(Text, nullable=True)
    direction = Column(Text, nullable=True)
    datetime = Column(DateTime(timezone=True), nullable=True)
    summary = Column(Text, nullable=True)
    sentiment_score = Column(Numeric, nullable=True)
    next_step = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    partner = relationship("Partner", backref="interactions")
    company = relationship("Company", backref="interactions")
    person = relationship("Person", backref="interactions")



