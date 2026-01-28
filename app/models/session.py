"""
Session management models for stateless operation.
"""

import uuid
from datetime import datetime, timedelta
from enum import Enum

from pydantic import BaseModel, Field

from .core import CompanyInfo, JobPosting, OptimizedDocuments, UserResume


class SessionStatus(str, Enum):
    """Session processing status."""

    CREATED = "created"
    RESUME_UPLOADED = "resume_uploaded"
    JOB_POSTED = "job_posted"
    COMPANY_RESEARCHED = "company_researched"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    EXPIRED = "expired"


class ProcessingStep(str, Enum):
    """Individual processing steps."""

    RESUME_ANALYSIS = "resume_analysis"
    JOB_ANALYSIS = "job_analysis"
    COMPANY_RESEARCH = "company_research"
    RESUME_OPTIMIZATION = "resume_optimization"
    COVER_LETTER_GENERATION = "cover_letter_generation"
    GAP_ANALYSIS = "gap_analysis"
    PDF_GENERATION = "pdf_generation"


class SessionData(BaseModel):
    """Core session data storage."""

    session_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    status: SessionStatus = Field(default=SessionStatus.CREATED)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    expires_at: datetime = Field(
        default_factory=lambda: datetime.utcnow() + timedelta(hours=1)
    )

    # User data
    user_resume: UserResume | None = None
    job_posting: JobPosting | None = None
    company_info: CompanyInfo | None = None

    # Generated documents
    optimized_documents: OptimizedDocuments | None = None

    # Processing metadata
    current_step: ProcessingStep | None = None
    progress: float = Field(default=0.0, ge=0.0, le=1.0)
    processing_start_time: datetime | None = None
    processing_end_time: datetime | None = None
    error_message: str | None = None

    # Custom user instructions
    custom_instructions: str | None = None

    def is_expired(self) -> bool:
        """Check if session has expired."""
        return datetime.utcnow() > self.expires_at

    def extend_expiry(self, hours: int = 1) -> None:
        """Extend session expiry time."""
        self.expires_at = datetime.utcnow() + timedelta(hours=hours)
        self.updated_at = datetime.utcnow()

    def update_progress(self, step: ProcessingStep, progress: float) -> None:
        """Update processing progress."""
        self.current_step = step
        self.progress = max(0.0, min(1.0, progress))
        self.updated_at = datetime.utcnow()

    def mark_processing_start(self) -> None:
        """Mark the start of processing."""
        self.status = SessionStatus.PROCESSING
        self.processing_start_time = datetime.utcnow()
        self.updated_at = datetime.utcnow()

    def mark_processing_complete(self) -> None:
        """Mark processing as complete."""
        self.status = SessionStatus.COMPLETED
        self.processing_end_time = datetime.utcnow()
        self.progress = 1.0
        self.current_step = None
        self.updated_at = datetime.utcnow()

    def mark_processing_failed(self, error_message: str) -> None:
        """Mark processing as failed."""
        self.status = SessionStatus.FAILED
        self.processing_end_time = datetime.utcnow()
        self.error_message = error_message
        self.updated_at = datetime.utcnow()

    def get_processing_time(self) -> float | None:
        """Get total processing time in seconds."""
        if self.processing_start_time and self.processing_end_time:
            return (
                self.processing_end_time - self.processing_start_time
            ).total_seconds()
        return None


class SessionManager(BaseModel):
    """In-memory session manager for stateless operation."""

    sessions: dict[str, SessionData] = Field(default_factory=dict)
    max_sessions: int = Field(default=1000)
    cleanup_interval: int = Field(default=300)  # 5 minutes

    def create_session(self) -> SessionData:
        """Create a new session."""
        session = SessionData()

        # Clean up expired sessions if we're at capacity
        if len(self.sessions) >= self.max_sessions:
            self.cleanup_expired_sessions()

        self.sessions[session.session_id] = session
        return session

    def get_session(self, session_id: str) -> SessionData | None:
        """Get session by ID."""
        session = self.sessions.get(session_id)
        if session and session.is_expired():
            self.delete_session(session_id)
            return None
        return session

    def update_session(self, session: SessionData) -> None:
        """Update session data."""
        session.updated_at = datetime.utcnow()
        self.sessions[session.session_id] = session

    def delete_session(self, session_id: str) -> bool:
        """Delete a session."""
        return self.sessions.pop(session_id, None) is not None

    def cleanup_expired_sessions(self) -> int:
        """Clean up expired sessions and return count of cleaned sessions."""
        expired_sessions = [
            session_id
            for session_id, session in self.sessions.items()
            if session.is_expired()
        ]

        for session_id in expired_sessions:
            del self.sessions[session_id]

        return len(expired_sessions)

    def get_session_count(self) -> int:
        """Get total number of active sessions."""
        return len(self.sessions)

    def get_sessions_by_status(self, status: SessionStatus) -> dict[str, SessionData]:
        """Get all sessions with a specific status."""
        return {
            session_id: session
            for session_id, session in self.sessions.items()
            if session.status == status and not session.is_expired()
        }


# Global session manager instance
session_manager = SessionManager()
