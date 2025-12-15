from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_
from uuid import UUID
from typing import Optional

from app.core.database import get_db
from app.core.security import get_current_active_user, require_admin
from app.models.insight import Insight
from app.models.user import User
from app.schemas.insight import Insight as InsightSchema, InsightCreate, InsightUpdate
from app.api.dependencies import PaginationParams, FilterParams, get_paginated_result

router = APIRouter(prefix="/insights", tags=["insights"])


@router.get("/", response_model=dict)
async def get_insights(
    company_id: Optional[UUID] = Query(None),
    pagination: PaginationParams = Depends(),
    filters: FilterParams = Depends(),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get insights with pagination and filtering"""
    query = select(Insight)
    
    if company_id:
        query = query.where(Insight.company_id == company_id)
    
    # Apply search filter
    if filters.search:
        query = query.where(
            or_(
                Insight.text.ilike(f"%{filters.search}%"),
                Insight.author.ilike(f"%{filters.search}%")
            )
        )
    
    # Apply sorting
    if filters.sort_by:
        sort_column = getattr(Insight, filters.sort_by, None)
        if sort_column:
            if filters.sort_order == "desc":
                query = query.order_by(sort_column.desc())
            else:
                query = query.order_by(sort_column.asc())
    else:
        query = query.order_by(Insight.created_at.desc())
    
    return await get_paginated_result(db, query, pagination, Insight)


@router.get("/{insight_id}", response_model=InsightSchema)
async def get_insight(
    insight_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get a specific insight"""
    result = await db.execute(select(Insight).where(Insight.id == insight_id))
    insight = result.scalar_one_or_none()
    if not insight:
        raise HTTPException(status_code=404, detail="Insight not found")
    return insight


@router.post("/", response_model=InsightSchema)
async def create_insight(
    insight: InsightCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin())
):
    """Create a new insight (admin only)"""
    db_insight = Insight(**insight.model_dump())
    db.add(db_insight)
    await db.commit()
    await db.refresh(db_insight)
    return db_insight


@router.put("/{insight_id}", response_model=InsightSchema)
async def update_insight(
    insight_id: UUID,
    insight_update: InsightUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin())
):
    """Update an insight (admin only)"""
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
async def delete_insight(
    insight_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin())
):
    """Delete an insight (admin only)"""
    result = await db.execute(select(Insight).where(Insight.id == insight_id))
    insight = result.scalar_one_or_none()
    if not insight:
        raise HTTPException(status_code=404, detail="Insight not found")
    
    await db.delete(insight)
    await db.commit()
    return {"message": "Insight deleted successfully"}

