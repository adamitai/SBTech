from sqlalchemy.ext.asyncio import AsyncSession
from app.models.partners import Partner
from app.models.companies import Company


async def calculate_fit_score(partner: Partner, company: Company, db: AsyncSession) -> float:
    """
    Calculate fit score between partner and company.
    This is a placeholder implementation - replace with actual scoring logic.
    """
    score = 0.0
    
    # Basic matching logic (placeholder)
    if partner.focus_areas and company.tags:
        overlap = set(partner.focus_areas) & set(company.tags)
        if overlap:
            score += len(overlap) * 10.0
    
    if partner.geographies and company.hq_country:
        if company.hq_country in partner.geographies:
            score += 20.0
    
    # Normalize to 0-100
    score = min(100.0, max(0.0, score))
    
    return score

