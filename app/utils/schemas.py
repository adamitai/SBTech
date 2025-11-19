from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime, date
from uuid import UUID


# Partner Schemas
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
    
    class Config:
        from_attributes = True


# Company Schemas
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
    
    class Config:
        from_attributes = True


# Match Schemas
class PartnerCompanyMatchBase(BaseModel):
    partner_id: UUID
    company_id: UUID
    fit_score: Optional[float] = None
    status: Optional[str] = None
    estimated_deal_size: Optional[float] = None
    estimated_probability: Optional[float] = None
    last_activity_at: Optional[datetime] = None
    partner_notes: Optional[str] = None
    hubspot_deal_id: Optional[str] = None


class PartnerCompanyMatchCreate(PartnerCompanyMatchBase):
    pass


class PartnerCompanyMatchUpdate(BaseModel):
    fit_score: Optional[float] = None
    status: Optional[str] = None
    estimated_deal_size: Optional[float] = None
    estimated_probability: Optional[float] = None
    last_activity_at: Optional[datetime] = None
    partner_notes: Optional[str] = None
    hubspot_deal_id: Optional[str] = None


class PartnerCompanyMatch(PartnerCompanyMatchBase):
    id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True


# Insight Schemas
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
    
    class Config:
        from_attributes = True


# Person Schemas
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
    
    class Config:
        from_attributes = True


# Interaction Schemas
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
    
    class Config:
        from_attributes = True


# Conference Schemas
class ConferenceBase(BaseModel):
    name: Optional[str] = None
    date_start: Optional[date] = None
    date_end: Optional[date] = None
    location: Optional[str] = None
    tags: Optional[List[str]] = None


class ConferenceCreate(ConferenceBase):
    pass


class ConferenceUpdate(BaseModel):
    name: Optional[str] = None
    date_start: Optional[date] = None
    date_end: Optional[date] = None
    location: Optional[str] = None
    tags: Optional[List[str]] = None


class Conference(ConferenceBase):
    id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True


# Conference Target Schemas
class ConferenceTargetBase(BaseModel):
    conference_id: UUID
    partner_id: UUID
    company_id: UUID
    priority: Optional[int] = None
    status: Optional[str] = None


class ConferenceTargetCreate(ConferenceTargetBase):
    pass


class ConferenceTargetUpdate(BaseModel):
    priority: Optional[int] = None
    status: Optional[str] = None


class ConferenceTarget(ConferenceTargetBase):
    id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True


# Feed Response
class PartnerFeedItem(BaseModel):
    company: Company
    match: PartnerCompanyMatch
    fit_score: float
    
    class Config:
        from_attributes = True

