from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import UUID
from typing import List

from app.database import get_db
from app.models.matches import PartnerCompanyMatch
from app.models.companies import Company
from app.models.partners import Partner
from app.utils.schemas import (
    PartnerCompanyMatch as MatchSchema,
    PartnerCompanyMatchCreate,
    PartnerCompanyMatchUpdate,
    PartnerFeedItem,
)
from app.services.scoring_service import calculate_fit_score

router = APIRouter(prefix="/matches", tags=["matches"])


@router.get("/", response_model=List[MatchSchema])
async def get_matches(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(PartnerCompanyMatch).offset(skip).limit(limit))
    return result.scalars().all()


@router.get("/{match_id}", response_model=MatchSchema)
async def get_match(match_id: UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(PartnerCompanyMatch).where(PartnerCompanyMatch.id == match_id))
    match = result.scalar_one_or_none()
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    return match


@router.get("/partner/{partner_id}/feed", response_model=List[PartnerFeedItem])
async def get_partner_feed(partner_id: UUID, db: AsyncSession = Depends(get_db)):
    """Get recommended companies for a partner"""
    # Get all matches for this partner
    result = await db.execute(
        select(PartnerCompanyMatch, Company)
        .join(Company, PartnerCompanyMatch.company_id == Company.id)
        .where(PartnerCompanyMatch.partner_id == partner_id)
        .order_by(PartnerCompanyMatch.fit_score.desc())
    )
    matches = result.all()
    
    feed_items = []
    for match, company in matches:
        feed_items.append(PartnerFeedItem(
            company=company,
            match=match,
            fit_score=float(match.fit_score) if match.fit_score else 0.0
        ))
    
    return feed_items


@router.post("/", response_model=MatchSchema)
async def create_match(match: PartnerCompanyMatchCreate, db: AsyncSession = Depends(get_db)):
    # Calculate fit score if not provided
    if match.fit_score is None:
        partner_result = await db.execute(select(Partner).where(Partner.id == match.partner_id))
        company_result = await db.execute(select(Company).where(Company.id == match.company_id))
        partner = partner_result.scalar_one_or_none()
        company = company_result.scalar_one_or_none()
        
        if not partner or not company:
            raise HTTPException(status_code=404, detail="Partner or Company not found")
        
        fit_score = await calculate_fit_score(partner, company, db)
        match.fit_score = fit_score
    
    db_match = PartnerCompanyMatch(**match.model_dump())
    db.add(db_match)
    await db.commit()
    await db.refresh(db_match)
    return db_match


@router.put("/{match_id}", response_model=MatchSchema)
async def update_match(
    match_id: UUID, match_update: PartnerCompanyMatchUpdate, db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(PartnerCompanyMatch).where(PartnerCompanyMatch.id == match_id))
    match = result.scalar_one_or_none()
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    
    update_data = match_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(match, field, value)
    
    await db.commit()
    await db.refresh(match)
    return match


@router.delete("/{match_id}")
async def delete_match(match_id: UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(PartnerCompanyMatch).where(PartnerCompanyMatch.id == match_id))
    match = result.scalar_one_or_none()
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    
    await db.delete(match)
    await db.commit()
    return {"message": "Match deleted successfully"}

