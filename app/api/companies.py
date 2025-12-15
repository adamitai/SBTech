from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_
from uuid import UUID

from app.core.database import get_db
from app.core.security import get_current_active_user, require_admin
from app.models.company import Company
from app.models.user import User
from app.schemas.company import Company as CompanySchema, CompanyCreate, CompanyUpdate
from app.api.dependencies import PaginationParams, FilterParams, get_paginated_result

router = APIRouter(prefix="/companies", tags=["companies"])


@router.get("/", response_model=dict)
async def get_companies(
    pagination: PaginationParams = Depends(),
    filters: FilterParams = Depends(),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get all companies with pagination and filtering"""
    query = select(Company)
    
    # Apply search filter
    if filters.search:
        query = query.where(
            or_(
                Company.name.ilike(f"%{filters.search}%"),
                Company.sector.ilike(f"%{filters.search}%"),
                Company.indication.ilike(f"%{filters.search}%")
            )
        )
    
    # Apply sorting
    if filters.sort_by:
        sort_column = getattr(Company, filters.sort_by, None)
        if sort_column:
            if filters.sort_order == "desc":
                query = query.order_by(sort_column.desc())
            else:
                query = query.order_by(sort_column.asc())
    else:
        query = query.order_by(Company.created_at.desc())
    
    return await get_paginated_result(db, query, pagination, Company)


@router.get("/{company_id}", response_model=CompanySchema)
async def get_company(
    company_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get a specific company"""
    result = await db.execute(select(Company).where(Company.id == company_id))
    company = result.scalar_one_or_none()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return company


@router.post("/", response_model=CompanySchema)
async def create_company(
    company: CompanyCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin())
):
    """Create a new company (admin only)"""
    db_company = Company(**company.model_dump())
    db.add(db_company)
    await db.commit()
    await db.refresh(db_company)
    return db_company


@router.put("/{company_id}", response_model=CompanySchema)
async def update_company(
    company_id: UUID,
    company_update: CompanyUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin())
):
    """Update a company (admin only)"""
    result = await db.execute(select(Company).where(Company.id == company_id))
    company = result.scalar_one_or_none()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    
    update_data = company_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(company, field, value)
    
    await db.commit()
    await db.refresh(company)
    return company


@router.delete("/{company_id}")
async def delete_company(
    company_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin())
):
    """Delete a company (admin only)"""
    result = await db.execute(select(Company).where(Company.id == company_id))
    company = result.scalar_one_or_none()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    
    await db.delete(company)
    await db.commit()
    return {"message": "Company deleted successfully"}



