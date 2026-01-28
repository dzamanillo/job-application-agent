"""
PDF export endpoints for downloading documents.
"""

from fastapi import APIRouter, HTTPException

router = APIRouter()


@router.get("/{session_id}/resume.pdf")
async def export_resume_pdf():
    """Export resume as PDF."""
    # TODO: Implement resume PDF export
    raise HTTPException(status_code=501, detail="Not implemented yet")


@router.get("/{session_id}/cover-letter.pdf")
async def export_cover_letter_pdf():
    """Export cover letter as PDF."""
    # TODO: Implement cover letter PDF export
    raise HTTPException(status_code=501, detail="Not implemented yet")
