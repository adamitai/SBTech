from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from uuid import UUID


class CompanyBase(BaseModel):
    name: str
    sector: Optional[str] = None
    indication: Optional[str] = None
    modality: Optional[str] = None
    stage: Optional[str] = None
    hq_country: Optional[str] = None
    size: Optional[str] = None
    revenue_range: Optional[str] = None
    public_private: Optional[str] = None
    tags: Optional[List[str]] = None
    website: Optional[str] = None
    description: Optional[str] = None


class CompanyCreate(CompanyBase):
    pass


class CompanyUpdate(BaseModel):
    name: Optional[str] = None
    sector: Optional[str] = None
    indication: Optional[str] = None
    modality: Optional[str] = None
    stage: Optional[str] = None
    hq_country: Optional[str] = None
    size: Optional[str] = None
    revenue_range: Optional[str] = None
    public_private: Optional[str] = None
    tags: Optional[List[str]] = None
    website: Optional[str] = None
    description: Optional[str] = None


class Company(CompanyBase):
    id: UUID
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True



