from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import UUID
from typing import List, Optional

from app.database import get_db
from app.models.conference_targets import ConferenceTarget
from app.utils.schemas import (
    ConferenceTarget as ConferenceTargetSchema,
    ConferenceTargetCreate,
    ConferenceTargetUpdate,
)

router = APIRouter(prefix="/conference-targets", tags=["conference-targets"])


@router.get("/", response_model=List[ConferenceTargetSchema])
async def get_conference_targets(
    conference_id: Optional[UUID] = None,
    partner_id: Optional[UUID] = None,
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    query = select(ConferenceTarget)
    if conference_id:
        query = query.where(ConferenceTarget.conference_id == conference_id)
    if partner_id:
        query = query.where(ConferenceTarget.partner_id == partner_id)
    query = query.offset(skip).limit(limit)
    
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/{target_id}", response_model=ConferenceTargetSchema)
async def get_conference_target(target_id: UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(ConferenceTarget).where(ConferenceTarget.id == target_id))
    target = result.scalar_one_or_none()
    if not target:
        raise HTTPException(status_code=404, detail="Conference target not found")
    return target


@router.post("/", response_model=ConferenceTargetSchema)
async def create_conference_target(
    target: ConferenceTargetCreate, db: AsyncSession = Depends(get_db)
):
    db_target = ConferenceTarget(**target.model_dump())
    db.add(db_target)
    await db.commit()
    await db.refresh(db_target)
    return db_target


@router.put("/{target_id}", response_model=ConferenceTargetSchema)
async def update_conference_target(
    target_id: UUID,
    target_update: ConferenceTargetUpdate,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(ConferenceTarget).where(ConferenceTarget.id == target_id))
    target = result.scalar_one_or_none()
    if not target:
        raise HTTPException(status_code=404, detail="Conference target not found")
    
    update_data = target_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(target, field, value)
    
    await db.commit()
    await db.refresh(target)
    return target


@router.delete("/{target_id}")
async def delete_conference_target(target_id: UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(ConferenceTarget).where(ConferenceTarget.id == target_id))
    target = result.scalar_one_or_none()
    if not target:
        raise HTTPException(status_code=404, detail="Conference target not found")
    
    await db.delete(target)
    await db.commit()
    return {"message": "Conference target deleted successfully"}

