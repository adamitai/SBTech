from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_
from uuid import UUID
from typing import Optional

from app.core.database import get_db
from app.core.security import get_current_active_user, require_admin
from app.models.person import Person
from app.models.user import User
from app.schemas.person import Person as PersonSchema, PersonCreate, PersonUpdate
from app.api.dependencies import PaginationParams, FilterParams, get_paginated_result

router = APIRouter(prefix="/people", tags=["people"])


@router.get("/", response_model=dict)
async def get_people(
    company_id: Optional[UUID] = Query(None),
    pagination: PaginationParams = Depends(),
    filters: FilterParams = Depends(),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get people with pagination and filtering"""
    query = select(Person)
    
    if company_id:
        query = query.where(Person.company_id == company_id)
    
    # Apply search filter
    if filters.search:
        query = query.where(
            or_(
                Person.name.ilike(f"%{filters.search}%"),
                Person.title.ilike(f"%{filters.search}%"),
                Person.email.ilike(f"%{filters.search}%")
            )
        )
    
    # Apply sorting
    if filters.sort_by:
        sort_column = getattr(Person, filters.sort_by, None)
        if sort_column:
            if filters.sort_order == "desc":
                query = query.order_by(sort_column.desc())
            else:
                query = query.order_by(sort_column.asc())
    else:
        query = query.order_by(Person.created_at.desc())
    
    return await get_paginated_result(db, query, pagination, Person)


@router.get("/{person_id}", response_model=PersonSchema)
async def get_person(
    person_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get a specific person"""
    result = await db.execute(select(Person).where(Person.id == person_id))
    person = result.scalar_one_or_none()
    if not person:
        raise HTTPException(status_code=404, detail="Person not found")
    return person


@router.post("/", response_model=PersonSchema)
async def create_person(
    person: PersonCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin())
):
    """Create a new person (admin only)"""
    db_person = Person(**person.model_dump())
    db.add(db_person)
    await db.commit()
    await db.refresh(db_person)
    return db_person


@router.put("/{person_id}", response_model=PersonSchema)
async def update_person(
    person_id: UUID,
    person_update: PersonUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin())
):
    """Update a person (admin only)"""
    result = await db.execute(select(Person).where(Person.id == person_id))
    person = result.scalar_one_or_none()
    if not person:
        raise HTTPException(status_code=404, detail="Person not found")
    
    update_data = person_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(person, field, value)
    
    await db.commit()
    await db.refresh(person)
    return person


@router.delete("/{person_id}")
async def delete_person(
    person_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin())
):
    """Delete a person (admin only)"""
    result = await db.execute(select(Person).where(Person.id == person_id))
    person = result.scalar_one_or_none()
    if not person:
        raise HTTPException(status_code=404, detail="Person not found")
    
    await db.delete(person)
    await db.commit()
    return {"message": "Person deleted successfully"}

