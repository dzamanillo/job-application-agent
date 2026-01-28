"""
Request and response models for API endpoints.
"""

from pydantic import BaseModel, Field, HttpUrl

from .core import CompanyInfo, CoverLetter, GapAnalysis, JobPosting, OptimizedResume


class FileUploadRequest(BaseModel):
    """Base file upload request validation."""

    file_type: str = Field(..., pattern=r"^(pdf|docx|txt)$")
    file_size: int = Field(..., ge=1, le=10485760)  # 10MB max


class ResumeUploadResponse(BaseModel):
    """Response for resume upload."""

    session_id: str = Field(..., min_length=1)
    status: str = Field(default="processing")
    message: str = Field(default="Resume uploaded successfully")
    extracted_info: dict | None = None


class JobPostingRequest(BaseModel):
    """Request for job posting processing."""

    url: HttpUrl | None = None
    text: str | None = Field(None, min_length=10, max_length=10000)


class JobPostingResponse(BaseModel):
    """Response for job posting processing."""

    session_id: str = Field(..., min_length=1)
    status: str = Field(default="processed")
    job_posting: JobPosting | None = None
    message: str = Field(default="Job posting processed successfully")


class CompanyResearchRequest(BaseModel):
    """Request for company research."""

    company_name: str = Field(..., min_length=1, max_length=100)
    website_url: HttpUrl | None = None


class CompanyResearchResponse(BaseModel):
    """Response for company research."""

    session_id: str = Field(..., min_length=1)
    status: str = Field(default="processed")
    company_info: CompanyInfo | None = None
    message: str = Field(default="Company research completed")


class DocumentGenerationRequest(BaseModel):
    """Request for document generation."""

    session_id: str = Field(..., min_length=1)
    include_cover_letter: bool = Field(default=True)
    include_gap_analysis: bool = Field(default=True)
    custom_instructions: str | None = Field(None, max_length=500)


class DocumentGenerationResponse(BaseModel):
    """Response for document generation."""

    session_id: str = Field(..., min_length=1)
    status: str = Field(default="completed")
    resume: OptimizedResume | None = None
    cover_letter: CoverLetter | None = None
    gap_analysis: GapAnalysis | None = None
    processing_time: float | None = None
    message: str = Field(default="Documents generated successfully")


class DocumentUpdateRequest(BaseModel):
    """Request for updating generated documents."""

    content: str = Field(..., min_length=1, max_length=5000)
    section: str | None = Field(None, max_length=50)
    regenerate_section: bool = Field(default=False)


class DocumentUpdateResponse(BaseModel):
    """Response for document updates."""

    session_id: str = Field(..., min_length=1)
    status: str = Field(default="updated")
    updated_content: str
    message: str = Field(default="Document updated successfully")


class ProcessingStatusResponse(BaseModel):
    """Response for processing status."""

    session_id: str = Field(..., min_length=1)
    status: str = Field(..., pattern=r"^(processing|completed|failed|not_found)$")
    progress: float = Field(..., ge=0.0, le=1.0)
    current_step: str | None = None
    estimated_time_remaining: int | None = None  # seconds
    error_message: str | None = None


class ErrorResponse(BaseModel):
    """Standard error response."""

    error: str = Field(..., min_length=1)
    message: str = Field(..., min_length=1)
    details: dict | None = None
    session_id: str | None = None


class HealthCheckResponse(BaseModel):
    """Health check response."""

    status: str = Field(default="healthy")
    service: str = Field(default="AI Resume Builder")
    version: str = Field(default="0.1.0")
    timestamp: str
    dependencies: dict | None = None
