from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from uuid import UUID


class InsightBase(BaseModel):
    company_id: UUID
    author: Optional[str] = None
    type: Optional[str] = None
    text: Optional[str] = None
    source_links: Optional[List[str]] = None


class InsightCreate(InsightBase):
    pass


class InsightUpdate(BaseModel):
    author: Optional[str] = None
    type: Optional[str] = None
    text: Optional[str] = None
    source_links: Optional[List[str]] = None


class Insight(InsightBase):
    id: UUID
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True



