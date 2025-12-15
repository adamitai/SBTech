from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from uuid import UUID


class PartnerBase(BaseModel):
    name: str
    type: Optional[str] = None
    focus_areas: Optional[List[str]] = None
    excluded_areas: Optional[List[str]] = None
    geographies: Optional[List[str]] = None
    notes: Optional[str] = None


class PartnerCreate(PartnerBase):
    pass


class PartnerUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    focus_areas: Optional[List[str]] = None
    excluded_areas: Optional[List[str]] = None
    geographies: Optional[List[str]] = None
    notes: Optional[str] = None


class Partner(PartnerBase):
    id: UUID
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True



