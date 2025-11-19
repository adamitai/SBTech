from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import UUID
from typing import List

from app.database import get_db
from app.models.partners import Partner
from app.utils.schemas import Partner as PartnerSchema, PartnerCreate, PartnerUpdate

router = APIRouter(prefix="/partners", tags=["partners"])


@router.get("/", response_model=List[PartnerSchema])
async def get_partners(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Partner).offset(skip).limit(limit))
    return result.scalars().all()


@router.get("/{partner_id}", response_model=PartnerSchema)
async def get_partner(partner_id: UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Partner).where(Partner.id == partner_id))
    partner = result.scalar_one_or_none()
    if not partner:
        raise HTTPException(status_code=404, detail="Partner not found")
    return partner


@router.post("/", response_model=PartnerSchema)
async def create_partner(partner: PartnerCreate, db: AsyncSession = Depends(get_db)):
    db_partner = Partner(**partner.model_dump())
    db.add(db_partner)
    await db.commit()
    await db.refresh(db_partner)
    return db_partner


@router.put("/{partner_id}", response_model=PartnerSchema)
async def update_partner(
    partner_id: UUID, partner_update: PartnerUpdate, db: AsyncSession = Depends(get_db)
):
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
async def delete_partner(partner_id: UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Partner).where(Partner.id == partner_id))
    partner = result.scalar_one_or_none()
    if not partner:
        raise HTTPException(status_code=404, detail="Partner not found")
    
    await db.delete(partner)
    await db.commit()
    return {"message": "Partner deleted successfully"}

