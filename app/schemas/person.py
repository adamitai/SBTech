from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID


class PersonBase(BaseModel):
    company_id: UUID
    name: Optional[str] = None
    title: Optional[str] = None
    function: Optional[str] = None
    email: Optional[str] = None
    linkedin: Optional[str] = None
    relationship_strength: Optional[int] = None
    notes: Optional[str] = None


class PersonCreate(PersonBase):
    pass


class PersonUpdate(BaseModel):
    name: Optional[str] = None
    title: Optional[str] = None
    function: Optional[str] = None
    email: Optional[str] = None
    linkedin: Optional[str] = None
    relationship_strength: Optional[int] = None
    notes: Optional[str] = None


class Person(PersonBase):
    id: UUID
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True



