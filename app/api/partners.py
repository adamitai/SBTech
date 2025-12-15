from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_
from uuid import UUID
from typing import Optional

from app.core.database import get_db
from app.core.security import get_current_active_user, require_admin
from app.models.partner import Partner
from app.models.user import User
from app.schemas.partner import Partner as PartnerSchema, PartnerCreate, PartnerUpdate
from app.api.dependencies import PaginationParams, FilterParams, get_paginated_result

router = APIRouter(prefix="/partners", tags=["partners"])


@router.get("/", response_model=dict)
async def get_partners(
    pagination: PaginationParams = Depends(),
    filters: FilterParams = Depends(),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get all partners with pagination and filtering (admin/analyst only)"""
    query = select(Partner)
    
    # Apply search filter
    if filters.search:
        query = query.where(
            or_(
                Partner.name.ilike(f"%{filters.search}%"),
                Partner.type.ilike(f"%{filters.search}%")
            )
        )
    
    # Apply sorting
    if filters.sort_by:
        sort_column = getattr(Partner, filters.sort_by, None)
        if sort_column:
            if filters.sort_order == "desc":
                query = query.order_by(sort_column.desc())
            else:
                query = query.order_by(sort_column.asc())
    else:
        query = query.order_by(Partner.created_at.desc())
    
    return await get_paginated_result(db, query, pagination, Partner)


@router.get("/me", response_model=PartnerSchema)
async def get_my_partner(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get partner linked to current user (partner role only)"""
    if current_user.role != "partner" or not current_user.partner_id:
        raise HTTPException(status_code=403, detail="No partner linked to this user")
    
    result = await db.execute(select(Partner).where(Partner.id == current_user.partner_id))
    partner = result.scalar_one_or_none()
    if not partner:
        raise HTTPException(status_code=404, detail="Partner not found")
    return partner


@router.get("/{partner_id}", response_model=PartnerSchema)
async def get_partner(
    partner_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get a specific partner"""
    # Partners can only see their own partner
    if current_user.role == "partner":
        if current_user.partner_id != partner_id:
            raise HTTPException(status_code=403, detail="Not authorized to view this partner")
    
    result = await db.execute(select(Partner).where(Partner.id == partner_id))
    partner = result.scalar_one_or_none()
    if not partner:
        raise HTTPException(status_code=404, detail="Partner not found")
    return partner


@router.post("/", response_model=PartnerSchema)
async def create_partner(
    partner: PartnerCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin())
):
    """Create a new partner (admin only)"""
    db_partner = Partner(**partner.model_dump())
    db.add(db_partner)
    await db.commit()
    await db.refresh(db_partner)
    return db_partner


@router.put("/{partner_id}", response_model=PartnerSchema)
async def update_partner(
    partner_id: UUID,
    partner_update: PartnerUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin())
):
    """Update a partner (admin only)"""
    result = await db.execute(select(Partner).where(Partner.id == partner_id))
    partner = result.scalar_one_or_none()
    if not partner:
        raise HTTPException(status_code=404, detail="Partner not found")
    
    update_data = partner_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(partner, field, value)
    
    await db.commit()
    await db.refresh(partner)
    return partner


@router.delete("/{partner_id}")
async def delete_partner(
    partner_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin())
):
    """Delete a partner (admin only)"""
    result = await db.execute(select(Partner).where(Partner.id == partner_id))
    partner = result.scalar_one_or_none()
    if not partner:
        raise HTTPException(status_code=404, detail="Partner not found")
    
    await db.delete(partner)
    await db.commit()
    return {"message": "Partner deleted successfully"}



