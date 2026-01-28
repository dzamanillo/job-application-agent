"""
Main API router that includes all endpoint routers.
"""

from fastapi import APIRouter

from app.api.endpoints import documents, export, status, upload

# Create main API router
api_router = APIRouter()

# Include endpoint routers
api_router.include_router(upload.router, prefix="/upload", tags=["upload"])
api_router.include_router(documents.router, prefix="/documents", tags=["documents"])
api_router.include_router(export.router, prefix="/export", tags=["export"])
api_router.include_router(status.router, prefix="/status", tags=["status"])
