from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.routers import (
    partners,
    companies,
    matches,
    insights,
    people,
    interactions,
    conferences,
    conference_targets,
)

app = FastAPI(
    title="SBTech Global Partner Portal API",
    description="Backend API for SBTech Global's Partner Portal",
    version="1.0.0",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(partners.router, prefix=settings.api_v1_prefix)
app.include_router(companies.router, prefix=settings.api_v1_prefix)
app.include_router(matches.router, prefix=settings.api_v1_prefix)
app.include_router(insights.router, prefix=settings.api_v1_prefix)
app.include_router(people.router, prefix=settings.api_v1_prefix)
app.include_router(interactions.router, prefix=settings.api_v1_prefix)
app.include_router(conferences.router, prefix=settings.api_v1_prefix)
app.include_router(conference_targets.router, prefix=settings.api_v1_prefix)


@app.get("/")
async def root():
    return {"message": "SBTech Global Partner Portal API", "version": "1.0.0"}


@app.get("/health")
async def health():
    return {"status": "healthy"}

