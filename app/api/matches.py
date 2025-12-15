from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from uuid import UUID
from typing import Optional

from app.core.database import get_db
from app.core.security import get_current_active_user, require_admin
from app.models.match import Match
from app.models.user import User
from app.schemas.match import Match as MatchSchema, MatchCreate, MatchUpdate
from app.api.dependencies import PaginationParams, FilterParams, get_paginated_result

router = APIRouter(prefix="/matches", tags=["matches"])


@router.get("/", response_model=dict)
async def get_matches(
    partner_id: Optional[UUID] = Query(None),
    company_id: Optional[UUID] = Query(None),
    pagination: PaginationParams = Depends(),
    filters: FilterParams = Depends(),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get matches with pagination and filtering"""
    query = select(Match)
    
    # Partner role can only see their own matches
    if current_user.role == "partner" and current_user.partner_id:
        query = query.where(Match.partner_id == current_user.partner_id)
    elif partner_id:
        query = query.where(Match.partner_id == partner_id)
    
    if company_id:
        query = query.where(Match.company_id == company_id)
    
    # Apply search filter (on status)
    if filters.search:
        query = query.where(Match.status.ilike(f"%{filters.search}%"))
    
    # Apply sorting
    if filters.sort_by:
        sort_column = getattr(Match, filters.sort_by, None)
        if sort_column:
            if filters.sort_order == "desc":
                query = query.order_by(sort_column.desc())
            else:
                query = query.order_by(sort_column.asc())
    else:
        query = query.order_by(Match.created_at.desc())
    
    return await get_paginated_result(db, query, pagination, Match)


@router.get("/{match_id}", response_model=MatchSchema)
async def get_match(
    match_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get a specific match"""
    result = await db.execute(select(Match).where(Match.id == match_id))
    match = result.scalar_one_or_none()
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    
    # Partner role can only see their own matches
    if current_user.role == "partner" and current_user.partner_id != match.partner_id:
        raise HTTPException(status_code=403, detail="Not authorized to view this match")
    
    return match


@router.post("/", response_model=MatchSchema)
async def create_match(
    match: MatchCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin())
):
    """Create a new match (admin only)"""
    db_match = Match(**match.model_dump())
    db.add(db_match)
    await db.commit()
    await db.refresh(db_match)
    return db_match


@router.put("/{match_id}", response_model=MatchSchema)
async def update_match(
    match_id: UUID,
    match_update: MatchUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Update a match (admin/analyst can update, partner can update their own)"""
    result = await db.execute(select(Match).where(Match.id == match_id))
    match = result.scalar_one_or_none()
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    
    # Partner role can only update their own matches
    if current_user.role == "partner" and current_user.partner_id != match.partner_id:
        raise HTTPException(status_code=403, detail="Not authorized to update this match")
    
    update_data = match_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(match, field, value)
    
    await db.commit()
    await db.refresh(match)
    return match


@router.delete("/{match_id}")
async def delete_match(
    match_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin())
):
    """Delete a match (admin only)"""
    result = await db.execute(select(Match).where(Match.id == match_id))
    match = result.scalar_one_or_none()
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    
    await db.delete(match)
    await db.commit()
    return {"message": "Match deleted successfully"}

