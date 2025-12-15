import logging
import time
from fastapi import FastAPI, Request, HTTPException, status, Header
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from typing import Optional

from app.core.config import settings
from app.api import (
    partners,
    companies,
    matches,
    insights,
    people,
    interactions,
    conferences,
    auth,
)

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="SBTech Global Partner Portal API",
    description="Backend API for SBTech Global's Partner Portal",
    version="2.0.0",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Base44 Secret Key authentication middleware
@app.middleware("http")
async def verify_base44_secret(request: Request, call_next):
    """Verify BASE44_SECRET_KEY for all requests"""
    # Skip authentication for health check and docs
    if request.url.path in ["/health", "/docs", "/openapi.json", "/redoc", "/"]:
        return await call_next(request)
    
    # Check if BASE44_SECRET_KEY is configured (ignore placeholder values)
    if not settings.base44_secret_key or settings.base44_secret_key in ["your-base44-secret-key-here", ""]:
        logger.warning("BASE44_SECRET_KEY not configured - allowing all requests")
        return await call_next(request)
    
    # Get secret key from header (check multiple header names)
    secret_key = (
        request.headers.get("X-Base44-Secret-Key") or 
        request.headers.get("BASE44_SECRET_KEY") or
        request.headers.get("X-Base44-Key")
    )
    
    if not secret_key:
        logger.warning(f"Missing BASE44_SECRET_KEY header for {request.url.path}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing BASE44_SECRET_KEY header. Please provide X-Base44-Secret-Key header."
        )
    
    # Verify secret key
    if secret_key != settings.base44_secret_key:
        logger.warning(f"Invalid BASE44_SECRET_KEY for {request.url.path}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid BASE44_SECRET_KEY"
        )
    
    # Secret key is valid, proceed
    return await call_next(request)


# Logging middleware
@app.middleware("http")
async def log_requests(request: Request, call_next):
    """Log all HTTP requests"""
    start_time = time.time()
    
    # Log request
    logger.info(f"Request: {request.method} {request.url.path}")
    
    # Process request
    response = await call_next(request)
    
    # Log response
    process_time = time.time() - start_time
    logger.info(
        f"Response: {request.method} {request.url.path} - "
        f"Status: {response.status_code} - "
        f"Time: {process_time:.3f}s"
    )
    
    return response


# Include routers
app.include_router(auth.router, prefix=settings.api_prefix)
app.include_router(partners.router, prefix=settings.api_prefix)
app.include_router(companies.router, prefix=settings.api_prefix)
app.include_router(matches.router, prefix=settings.api_prefix)
app.include_router(insights.router, prefix=settings.api_prefix)
app.include_router(people.router, prefix=settings.api_prefix)
app.include_router(interactions.router, prefix=settings.api_prefix)
app.include_router(conferences.router, prefix=settings.api_prefix)


@app.get("/")
async def root():
    return {
        "message": "SBTech Global Partner Portal API",
        "version": "2.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "SBTech Global Partner Portal API"
    }
