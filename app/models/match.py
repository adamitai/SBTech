from sqlalchemy import Column, String, Numeric, Text, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid
from app.core.database import Base


class Match(Base):
    __tablename__ = "partner_company_matches"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    partner_id = Column(UUID(as_uuid=True), ForeignKey("partners.id", ondelete="CASCADE"), nullable=False)
    company_id = Column(UUID(as_uuid=True), ForeignKey("companies.id", ondelete="CASCADE"), nullable=False)
    fit_score = Column(Numeric, nullable=True)
    status = Column(String, nullable=True)  # 'Suggested', 'Viewed', 'Interested', etc.
    estimated_deal_size = Column(Numeric, nullable=True)
    estimated_probability = Column(Numeric, nullable=True)
    last_activity_at = Column(DateTime(timezone=True), nullable=True)
    partner_notes = Column(Text, nullable=True)
    hubspot_deal_id = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    partner = relationship("Partner", backref="matches")
    company = relationship("Company", backref="matches")



