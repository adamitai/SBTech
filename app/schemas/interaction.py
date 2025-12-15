from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID


class InteractionBase(BaseModel):
    partner_id: UUID
    company_id: Optional[UUID] = None
    person_id: Optional[UUID] = None
    channel: Optional[str] = None
    direction: Optional[str] = None
    datetime: Optional[datetime] = None
    summary: Optional[str] = None
    sentiment_score: Optional[float] = None
    next_step: Optional[str] = None


class InteractionCreate(InteractionBase):
    pass


class InteractionUpdate(BaseModel):
    company_id: Optional[UUID] = None
    person_id: Optional[UUID] = None
    channel: Optional[str] = None
    direction: Optional[str] = None
    datetime: Optional[datetime] = None
    summary: Optional[str] = None
    sentiment_score: Optional[float] = None
    next_step: Optional[str] = None


class Interaction(InteractionBase):
    id: UUID
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True



