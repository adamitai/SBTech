from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_
from uuid import UUID

from app.core.database import get_db
from app.core.security import get_current_active_user, require_admin
from app.models.conference import Conference
from app.models.user import User
from app.schemas.conference import Conference as ConferenceSchema, ConferenceCreate, ConferenceUpdate
from app.api.dependencies import PaginationParams, FilterParams, get_paginated_result

router = APIRouter(prefix="/conferences", tags=["conferences"])


@router.get("/", response_model=dict)
async def get_conferences(
    pagination: PaginationParams = Depends(),
    filters: FilterParams = Depends(),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get conferences with pagination and filtering"""
    query = select(Conference)
    
    # Apply search filter
    if filters.search:
        query = query.where(
            or_(
                Conference.name.ilike(f"%{filters.search}%"),
                Conference.location.ilike(f"%{filters.search}%")
            )
        )
    
    # Apply sorting
    if filters.sort_by:
        sort_column = getattr(Conference, filters.sort_by, None)
        if sort_column:
            if filters.sort_order == "desc":
                query = query.order_by(sort_column.desc())
            else:
                query = query.order_by(sort_column.asc())
    else:
        query = query.order_by(Conference.created_at.desc())
    
    return await get_paginated_result(db, query, pagination, Conference)


@router.get("/{conference_id}", response_model=ConferenceSchema)
async def get_conference(
    conference_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get a specific conference"""
    result = await db.execute(select(Conference).where(Conference.id == conference_id))
    conference = result.scalar_one_or_none()
    if not conference:
        raise HTTPException(status_code=404, detail="Conference not found")
    return conference


@router.post("/", response_model=ConferenceSchema)
async def create_conference(
    conference: ConferenceCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin())
):
    """Create a new conference (admin only)"""
    db_conference = Conference(**conference.model_dump())
    db.add(db_conference)
    await db.commit()
    await db.refresh(db_conference)
    return db_conference


@router.put("/{conference_id}", response_model=ConferenceSchema)
async def update_conference(
    conference_id: UUID,
    conference_update: ConferenceUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin())
):
    """Update a conference (admin only)"""
    result = await db.execute(select(Conference).where(Conference.id == conference_id))
    conference = result.scalar_one_or_none()
    if not conference:
        raise HTTPException(status_code=404, detail="Conference not found")
    
    update_data = conference_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(conference, field, value)
    
    await db.commit()
    await db.refresh(conference)
    return conference


@router.delete("/{conference_id}")
async def delete_conference(
    conference_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin())
):
    """Delete a conference (admin only)"""
    result = await db.execute(select(Conference).where(Conference.id == conference_id))
    conference = result.scalar_one_or_none()
    if not conference:
        raise HTTPException(status_code=404, detail="Conference not found")
    
    await db.delete(conference)
    await db.commit()
    return {"message": "Conference deleted successfully"}



