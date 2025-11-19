from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import UUID
from typing import List

from app.database import get_db
from app.models.conferences import Conference
from app.utils.schemas import Conference as ConferenceSchema, ConferenceCreate, ConferenceUpdate

router = APIRouter(prefix="/conferences", tags=["conferences"])


@router.get("/", response_model=List[ConferenceSchema])
async def get_conferences(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Conference).offset(skip).limit(limit))
    return result.scalars().all()


@router.get("/{conference_id}", response_model=ConferenceSchema)
async def get_conference(conference_id: UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Conference).where(Conference.id == conference_id))
    conference = result.scalar_one_or_none()
    if not conference:
        raise HTTPException(status_code=404, detail="Conference not found")
    return conference


@router.post("/", response_model=ConferenceSchema)
async def create_conference(conference: ConferenceCreate, db: AsyncSession = Depends(get_db)):
    db_conference = Conference(**conference.model_dump())
    db.add(db_conference)
    await db.commit()
    await db.refresh(db_conference)
    return db_conference


@router.put("/{conference_id}", response_model=ConferenceSchema)
async def update_conference(
    conference_id: UUID,
    conference_update: ConferenceUpdate,
    db: AsyncSession = Depends(get_db)
):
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
async def delete_conference(conference_id: UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Conference).where(Conference.id == conference_id))
    conference = result.scalar_one_or_none()
    if not conference:
        raise HTTPException(status_code=404, detail="Conference not found")
    
    await db.delete(conference)
    await db.commit()
    return {"message": "Conference deleted successfully"}

