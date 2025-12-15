from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_
from uuid import UUID
from typing import Optional

from app.core.database import get_db
from app.core.security import get_current_active_user, require_admin
from app.models.interaction import Interaction
from app.models.user import User
from app.schemas.interaction import Interaction as InteractionSchema, InteractionCreate, InteractionUpdate
from app.api.dependencies import PaginationParams, FilterParams, get_paginated_result

router = APIRouter(prefix="/interactions", tags=["interactions"])


@router.get("/", response_model=dict)
async def get_interactions(
    partner_id: Optional[UUID] = Query(None),
    company_id: Optional[UUID] = Query(None),
    pagination: PaginationParams = Depends(),
    filters: FilterParams = Depends(),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get interactions with pagination and filtering"""
    query = select(Interaction)
    
    # Partner role can only see their own interactions
    if current_user.role == "partner" and current_user.partner_id:
        query = query.where(Interaction.partner_id == current_user.partner_id)
    elif partner_id:
        query = query.where(Interaction.partner_id == partner_id)
    
    if company_id:
        query = query.where(Interaction.company_id == company_id)
    
    # Apply search filter
    if filters.search:
        query = query.where(
            or_(
                Interaction.summary.ilike(f"%{filters.search}%"),
                Interaction.channel.ilike(f"%{filters.search}%")
            )
        )
    
    # Apply sorting
    if filters.sort_by:
        sort_column = getattr(Interaction, filters.sort_by, None)
        if sort_column:
            if filters.sort_order == "desc":
                query = query.order_by(sort_column.desc())
            else:
                query = query.order_by(sort_column.asc())
    else:
        query = query.order_by(Interaction.created_at.desc())
    
    return await get_paginated_result(db, query, pagination, Interaction)


@router.get("/{interaction_id}", response_model=InteractionSchema)
async def get_interaction(
    interaction_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get a specific interaction"""
    result = await db.execute(select(Interaction).where(Interaction.id == interaction_id))
    interaction = result.scalar_one_or_none()
    if not interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")
    
    # Partner role can only see their own interactions
    if current_user.role == "partner" and current_user.partner_id != interaction.partner_id:
        raise HTTPException(status_code=403, detail="Not authorized to view this interaction")
    
    return interaction


@router.post("/", response_model=InteractionSchema)
async def create_interaction(
    interaction: InteractionCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin())
):
    """Create a new interaction (admin only)"""
    db_interaction = Interaction(**interaction.model_dump())
    db.add(db_interaction)
    await db.commit()
    await db.refresh(db_interaction)
    return db_interaction


@router.put("/{interaction_id}", response_model=InteractionSchema)
async def update_interaction(
    interaction_id: UUID,
    interaction_update: InteractionUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Update an interaction (admin/analyst can update, partner can update their own)"""
    result = await db.execute(select(Interaction).where(Interaction.id == interaction_id))
    interaction = result.scalar_one_or_none()
    if not interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")
    
    # Partner role can only update their own interactions
    if current_user.role == "partner" and current_user.partner_id != interaction.partner_id:
        raise HTTPException(status_code=403, detail="Not authorized to update this interaction")
    
    update_data = interaction_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(interaction, field, value)
    
    await db.commit()
    await db.refresh(interaction)
    return interaction


@router.delete("/{interaction_id}")
async def delete_interaction(
    interaction_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin())
):
    """Delete an interaction (admin only)"""
    result = await db.execute(select(Interaction).where(Interaction.id == interaction_id))
    interaction = result.scalar_one_or_none()
    if not interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")
    
    await db.delete(interaction)
    await db.commit()
    return {"message": "Interaction deleted successfully"}

