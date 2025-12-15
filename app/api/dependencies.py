from typing import Optional
from fastapi import Query
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession


class PaginationParams:
    def __init__(
        self,
        skip: int = Query(0, ge=0, description="Number of records to skip"),
        limit: int = Query(100, ge=1, le=1000, description="Maximum number of records to return")
    ):
        self.skip = skip
        self.limit = limit


class FilterParams:
    def __init__(
        self,
        search: Optional[str] = Query(None, description="Search term for filtering"),
        sort_by: Optional[str] = Query(None, description="Field to sort by"),
        sort_order: Optional[str] = Query("asc", regex="^(asc|desc)$", description="Sort order")
    ):
        self.search = search
        self.sort_by = sort_by
        self.sort_order = sort_order


async def get_paginated_result(
    db: AsyncSession,
    query,
    pagination: PaginationParams,
    model_class
):
    """Get paginated results with total count"""
    # Get total count
    count_query = select(func.count()).select_from(query.subquery())
    total_result = await db.execute(count_query)
    total = total_result.scalar()
    
    # Apply pagination
    paginated_query = query.offset(pagination.skip).limit(pagination.limit)
    result = await db.execute(paginated_query)
    items = result.scalars().all()
    
    return {
        "items": items,
        "total": total,
        "skip": pagination.skip,
        "limit": pagination.limit
    }



