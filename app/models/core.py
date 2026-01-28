"""
Core data models for the AI Resume Builder application.
"""

from datetime import date, datetime
from enum import Enum

from pydantic import BaseModel, EmailStr, Field, HttpUrl, field_validator

from .validators import (
    validate_date_range,
    validate_email_format,
    validate_gpa,
    validate_phone_number,
    validate_skills_list,
    validate_text_length,
)


class ContactInfo(BaseModel):
    """Contact information for a user."""

    full_name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    phone: str | None = Field(None, max_length=20)
    location: str | None = Field(None, max_length=100)
    linkedin_url: HttpUrl | None = None
    portfolio_url: HttpUrl | None = None

    @field_validator("email")
    @classmethod
    def validate_email(cls, v):
        return validate_email_format(v)

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, v):
        return validate_phone_number(v)

    @field_validator("full_name", "location")
    @classmethod
    def validate_text_fields(cls, v):
        if v:
            return validate_text_length(v, min_length=1, max_length=100)
        return v


class WorkExperience(BaseModel):
    """Work experience entry."""

    job_title: str = Field(..., min_length=1, max_length=100)
    company: str = Field(..., min_length=1, max_length=100)
    location: str | None = Field(None, max_length=100)
    start_date: date
    end_date: date | None = None
    is_current: bool = False
    description: str = Field(..., min_length=1)
    achievements: list[str] = Field(default_factory=list)
    technologies: list[str] = Field(default_factory=list)

    @field_validator("end_date")
    @classmethod
    def validate_end_date(cls, v, info):
        if info.data.get("start_date"):
            return validate_date_range(info.data["start_date"], v)
        return v

    @field_validator("is_current")
    @classmethod
    def validate_current_position(cls, v, info):
        if v and info.data.get("end_date"):
            raise ValueError("Current position cannot have an end date")
        if not v and not info.data.get("end_date"):
            raise ValueError("Non-current position must have an end date")
        return v

    @field_validator("achievements", "technologies")
    @classmethod
    def validate_lists(cls, v):
        return validate_skills_list(v)


class Education(BaseModel):
    """Education entry."""

    degree: str = Field(..., min_length=1, max_length=100)
    institution: str = Field(..., min_length=1, max_length=100)
    location: str | None = Field(None, max_length=100)
    graduation_date: date | None = None
    gpa: float | None = Field(None, ge=0.0, le=4.0)
    relevant_coursework: list[str] = Field(default_factory=list)
    honors: list[str] = Field(default_factory=list)

    @field_validator("gpa")
    @classmethod
    def validate_gpa_value(cls, v):
        return validate_gpa(v)

    @field_validator("relevant_coursework", "honors")
    @classmethod
    def validate_lists(cls, v):
        return validate_skills_list(v)


class Certification(BaseModel):
    """Professional certification."""

    name: str = Field(..., min_length=1, max_length=100)
    issuing_organization: str = Field(..., min_length=1, max_length=100)
    issue_date: date | None = None
    expiration_date: date | None = None
    credential_id: str | None = Field(None, max_length=100)
    credential_url: HttpUrl | None = None


class UserResume(BaseModel):
    """Complete user resume data."""

    contact_info: ContactInfo
    summary: str | None = Field(None, max_length=500)
    experience: list[WorkExperience] = Field(default_factory=list)
    education: list[Education] = Field(default_factory=list)
    skills: list[str] = Field(default_factory=list)
    certifications: list[Certification] = Field(default_factory=list)
    languages: list[str] = Field(default_factory=list)
    projects: list[str] = Field(default_factory=list)

    @field_validator("skills", "languages", "projects")
    @classmethod
    def validate_skill_lists(cls, v):
        return validate_skills_list(v)

    @field_validator("summary")
    @classmethod
    def validate_summary_text(cls, v):
        if v:
            return validate_text_length(v, min_length=10, max_length=500)
        return v


class JobPosting(BaseModel):
    """Job posting information."""

    title: str = Field(..., min_length=1, max_length=200)
    company: str = Field(..., min_length=1, max_length=100)
    location: str | None = Field(None, max_length=100)
    description: str = Field(..., min_length=1)
    requirements: list[str] = Field(default_factory=list)
    preferred_qualifications: list[str] = Field(default_factory=list)
    responsibilities: list[str] = Field(default_factory=list)
    salary_range: str | None = Field(None, max_length=100)
    employment_type: str | None = Field(None, max_length=50)
    url: HttpUrl | None = None
    posted_date: datetime | None = None


class CompanyInfo(BaseModel):
    """Company information extracted from research."""

    name: str = Field(..., min_length=1, max_length=100)
    website_url: HttpUrl
    about: str | None = Field(None, max_length=2000)
    mission: str | None = Field(None, max_length=500)
    values: list[str] = Field(default_factory=list)
    culture_keywords: list[str] = Field(default_factory=list)
    industry: str | None = Field(None, max_length=100)
    size: str | None = Field(None, max_length=50)
    founded: int | None = Field(None, ge=1800, le=2030)


class OptimizedResume(BaseModel):
    """Optimized resume tailored for a specific job."""

    original_resume: UserResume
    job_posting: JobPosting
    contact_info: ContactInfo
    summary: str = Field(..., max_length=500)
    experience: list[WorkExperience]
    education: list[Education]
    skills: list[str]
    certifications: list[Certification] = Field(default_factory=list)
    languages: list[str] = Field(default_factory=list)
    projects: list[str] = Field(default_factory=list)
    optimization_notes: list[str] = Field(default_factory=list)


class CoverLetter(BaseModel):
    """Generated cover letter."""

    content: str = Field(..., min_length=100, max_length=2000)
    job_posting: JobPosting
    company_info: CompanyInfo | None = None
    word_count: int = Field(..., ge=0)
    tone: str = Field(default="professional")
    personalization_elements: list[str] = Field(default_factory=list)


class GapType(str, Enum):
    """Types of qualification gaps."""

    REQUIRED_SKILL = "required_skill"
    PREFERRED_SKILL = "preferred_skill"
    EXPERIENCE_LEVEL = "experience_level"
    EDUCATION = "education"
    CERTIFICATION = "certification"


class QualificationGap(BaseModel):
    """Individual qualification gap."""

    gap_type: GapType
    description: str = Field(..., min_length=1, max_length=200)
    importance: str = Field(..., pattern=r"^(high|medium|low)$")
    recommendation: str | None = Field(None, max_length=300)


class GapAnalysis(BaseModel):
    """Complete gap analysis between user qualifications and job requirements."""

    job_posting: JobPosting
    user_resume: UserResume
    missing_skills: list[QualificationGap] = Field(default_factory=list)
    experience_gaps: list[QualificationGap] = Field(default_factory=list)
    education_gaps: list[QualificationGap] = Field(default_factory=list)
    strengths: list[str] = Field(default_factory=list)
    overall_match_score: float = Field(..., ge=0.0, le=1.0)
    recommendations: list[str] = Field(default_factory=list)


class OptimizedDocuments(BaseModel):
    """Complete set of optimized documents."""

    resume: OptimizedResume
    cover_letter: CoverLetter
    gap_analysis: GapAnalysis
    session_id: str = Field(..., min_length=1, max_length=100)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    processing_time: float | None = Field(None, ge=0.0)
