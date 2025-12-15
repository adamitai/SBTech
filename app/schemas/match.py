from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID


class MatchBase(BaseModel):
    partner_id: UUID
    company_id: UUID
    fit_score: Optional[float] = None
    status: Optional[str] = None
    estimated_deal_size: Optional[float] = None
    estimated_probability: Optional[float] = None
    last_activity_at: Optional[datetime] = None
    partner_notes: Optional[str] = None
    hubspot_deal_id: Optional[str] = None


class MatchCreate(MatchBase):
    pass


class MatchUpdate(BaseModel):
    fit_score: Optional[float] = None
    status: Optional[str] = None
    estimated_deal_size: Optional[float] = None
    estimated_probability: Optional[float] = None
    last_activity_at: Optional[datetime] = None
    partner_notes: Optional[str] = None
    hubspot_deal_id: Optional[str] = None


class Match(MatchBase):
    id: UUID
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True



