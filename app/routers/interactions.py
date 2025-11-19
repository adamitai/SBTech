from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import UUID
from typing import List, Optional
from pydantic import BaseModel

from app.database import get_db
from app.models.interactions import Interaction
from app.utils.schemas import Interaction as InteractionSchema, InteractionCreate, InteractionUpdate
from app.services.meeting_ai_service import process_meeting_recap

router = APIRouter(prefix="/interactions", tags=["interactions"])


class MeetingRecapRequest(BaseModel):
    partner_id: UUID
    company_id: UUID
    recap_text: str


@router.get("/", response_model=List[InteractionSchema])
async def get_interactions(
    partner_id: Optional[UUID] = None,
    company_id: Optional[UUID] = None,
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    query = select(Interaction)
    if partner_id:
        query = query.where(Interaction.partner_id == partner_id)
    if company_id:
        query = query.where(Interaction.company_id == company_id)
    query = query.offset(skip).limit(limit)
    
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/{interaction_id}", response_model=InteractionSchema)
async def get_interaction(interaction_id: UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Interaction).where(Interaction.id == interaction_id))
    interaction = result.scalar_one_or_none()
    if not interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")
    return interaction


@router.post("/", response_model=InteractionSchema)
async def create_interaction(interaction: InteractionCreate, db: AsyncSession = Depends(get_db)):
    db_interaction = Interaction(**interaction.model_dump())
    db.add(db_interaction)
    await db.commit()
    await db.refresh(db_interaction)
    return db_interaction


@router.post("/meeting-recap", response_model=InteractionSchema)
async def ingest_meeting_recap(
    request: MeetingRecapRequest,
    db: AsyncSession = Depends(get_db)
):
    """Ingest meeting recap and extract insights"""
    summary, sentiment, next_step = await process_meeting_recap(request.recap_text, db)
    
    db_interaction = Interaction(
        partner_id=request.partner_id,
        company_id=request.company_id,
        channel="meeting",
        summary=summary,
        sentiment_score=sentiment,
        next_step=next_step
    )
    db.add(db_interaction)
    await db.commit()
    await db.refresh(db_interaction)
    return db_interaction


@router.put("/{interaction_id}", response_model=InteractionSchema)
async def update_interaction(
    interaction_id: UUID,
    interaction_update: InteractionUpdate,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Interaction).where(Interaction.id == interaction_id))
    interaction = result.scalar_one_or_none()
    if not interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")
    
    update_data = interaction_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(interaction, field, value)
    
    await db.commit()
    await db.refresh(interaction)
    return interaction


@router.delete("/{interaction_id}")
async def delete_interaction(interaction_id: UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Interaction).where(Interaction.id == interaction_id))
    interaction = result.scalar_one_or_none()
    if not interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")
    
    await db.delete(interaction)
    await db.commit()
    return {"message": "Interaction deleted successfully"}

