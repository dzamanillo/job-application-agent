"""
Status and health check endpoints.
"""

from fastapi import APIRouter, HTTPException

router = APIRouter()


@router.get("/{session_id}")
async def get_processing_status():
    """Get processing status for a session."""
    # TODO: Implement status tracking
    raise HTTPException(status_code=501, detail="Not implemented yet")


@router.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "AI Resume Builder"}
