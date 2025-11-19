from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import UUID
from typing import List, Optional

from app.database import get_db
from app.models.people import Person
from app.utils.schemas import Person as PersonSchema, PersonCreate, PersonUpdate

router = APIRouter(prefix="/people", tags=["people"])


@router.get("/", response_model=List[PersonSchema])
async def get_people(
    company_id: Optional[UUID] = None, skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)
):
    query = select(Person)
    if company_id:
        query = query.where(Person.company_id == company_id)
    query = query.offset(skip).limit(limit)
    
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/{person_id}", response_model=PersonSchema)
async def get_person(person_id: UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Person).where(Person.id == person_id))
    person = result.scalar_one_or_none()
    if not person:
        raise HTTPException(status_code=404, detail="Person not found")
    return person


@router.post("/", response_model=PersonSchema)
async def create_person(person: PersonCreate, db: AsyncSession = Depends(get_db)):
    db_person = Person(**person.model_dump())
    db.add(db_person)
    await db.commit()
    await db.refresh(db_person)
    return db_person


@router.put("/{person_id}", response_model=PersonSchema)
async def update_person(
    person_id: UUID, person_update: PersonUpdate, db: AsyncSession = Depends(get_db)
):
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
async def delete_person(person_id: UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Person).where(Person.id == person_id))
    person = result.scalar_one_or_none()
    if not person:
        raise HTTPException(status_code=404, detail="Person not found")
    
    await db.delete(person)
    await db.commit()
    return {"message": "Person deleted successfully"}

