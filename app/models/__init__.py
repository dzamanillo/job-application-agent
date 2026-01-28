"""
Data models for the AI Resume Builder application.
"""

from .core import (
    Certification,
    CompanyInfo,
    ContactInfo,
    CoverLetter,
    Education,
    GapAnalysis,
    GapType,
    JobPosting,
    OptimizedDocuments,
    OptimizedResume,
    QualificationGap,
    UserResume,
    WorkExperience,
)
from .requests import (
    CompanyResearchRequest,
    CompanyResearchResponse,
    DocumentGenerationRequest,
    DocumentGenerationResponse,
    DocumentUpdateRequest,
    DocumentUpdateResponse,
    ErrorResponse,
    FileUploadRequest,
    HealthCheckResponse,
    JobPostingRequest,
    JobPostingResponse,
    ProcessingStatusResponse,
    ResumeUploadResponse,
)
from .session import (
    ProcessingStep,
    SessionData,
    SessionManager,
    SessionStatus,
    session_manager,
)
from .validators import (
    ModelValidationError,
    ValidationErrorDetail,
    ValidationMixin,
    handle_validation_error,
    validate_email_format,
    validate_file_extension,
    validate_phone_number,
    validate_session_id,
)

__all__ = [
    # Core models
    "Certification",
    "CompanyInfo",
    "ContactInfo",
    "CoverLetter",
    "Education",
    "GapAnalysis",
    "GapType",
    "JobPosting",
    "OptimizedDocuments",
    "OptimizedResume",
    "QualificationGap",
    "UserResume",
    "WorkExperience",
    # Request/Response models
    "CompanyResearchRequest",
    "CompanyResearchResponse",
    "DocumentGenerationRequest",
    "DocumentGenerationResponse",
    "DocumentUpdateRequest",
    "DocumentUpdateResponse",
    "ErrorResponse",
    "FileUploadRequest",
    "HealthCheckResponse",
    "JobPostingRequest",
    "JobPostingResponse",
    "ProcessingStatusResponse",
    "ResumeUploadResponse",
    # Session models
    "ProcessingStep",
    "SessionData",
    "SessionManager",
    "SessionStatus",
    "session_manager",
    # Validation
    "ModelValidationError",
    "ValidationErrorDetail",
    "ValidationMixin",
    "handle_validation_error",
    "validate_email_format",
    "validate_file_extension",
    "validate_phone_number",
    "validate_session_id",
]
