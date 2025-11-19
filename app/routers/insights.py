from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import UUID
from typing import List, Optional

from app.database import get_db
from app.models.insights import Insight
from app.utils.schemas import Insight as InsightSchema, InsightCreate, InsightUpdate
from app.services.meeting_ai_service import generate_ai_insight

router = APIRouter(prefix="/insights", tags=["insights"])


@router.get("/", response_model=List[InsightSchema])
async def get_insights(
    company_id: Optional[UUID] = None, skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)
):
    query = select(Insight)
    if company_id:
        query = query.where(Insight.company_id == company_id)
    query = query.offset(skip).limit(limit)
    
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/{insight_id}", response_model=InsightSchema)
async def get_insight(insight_id: UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Insight).where(Insight.id == insight_id))
    insight = result.scalar_one_or_none()
    if not insight:
        raise HTTPException(status_code=404, detail="Insight not found")
    return insight


@router.post("/", response_model=InsightSchema)
async def create_insight(insight: InsightCreate, db: AsyncSession = Depends(get_db)):
    db_insight = Insight(**insight.model_dump())
    db.add(db_insight)
    await db.commit()
    await db.refresh(db_insight)
    return db_insight


@router.post("/generate-ai/{company_id}", response_model=InsightSchema)
async def generate_insight(company_id: UUID, db: AsyncSession = Depends(get_db)):
    """Generate AI insight for a company (placeholder)"""
    insight_text = await generate_ai_insight(company_id, db)
    
    db_insight = Insight(
        company_id=company_id,
        type="ai",
        text=insight_text,
        author="AI"
    )
    db.add(db_insight)
    await db.commit()
    await db.refresh(db_insight)
    return db_insight


@router.put("/{insight_id}", response_model=InsightSchema)
async def update_insight(
    insight_id: UUID, insight_update: InsightUpdate, db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Insight).where(Insight.id == insight_id))
    insight = result.scalar_one_or_none()
    if not insight:
        raise HTTPException(status_code=404, detail="Insight not found")
    
    update_data = insight_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(insight, field, value)
    
    await db.commit()
    await db.refresh(insight)
    return insight


@router.delete("/{insight_id}")
async def delete_insight(insight_id: UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Insight).where(Insight.id == insight_id))
    insight = result.scalar_one_or_none()
    if not insight:
        raise HTTPException(status_code=404, detail="Insight not found")
    
    await db.delete(insight)
    await db.commit()
    return {"message": "Insight deleted successfully"}

