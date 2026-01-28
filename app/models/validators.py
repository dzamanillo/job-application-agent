"""
Custom validators and error handling for data models.
"""

import re
from datetime import date
from typing import Any

from pydantic import BaseModel, ValidationError


class ValidationErrorDetail(BaseModel):
    """Detailed validation error information."""

    field: str
    message: str
    invalid_value: Any
    error_type: str


class ModelValidationError(Exception):
    """Custom exception for model validation errors."""

    def __init__(self, errors: list[ValidationErrorDetail], model_name: str = ""):
        self.errors = errors
        self.model_name = model_name
        super().__init__(f"Validation failed for {model_name}")

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for API responses."""
        return {
            "error": "validation_error",
            "model": self.model_name,
            "details": [
                {
                    "field": error.field,
                    "message": error.message,
                    "invalid_value": error.invalid_value,
                    "error_type": error.error_type,
                }
                for error in self.errors
            ],
        }


def validate_phone_number(phone: str | None) -> str | None:
    """Validate phone number format."""
    if not phone:
        return phone

    # Remove all non-digit characters
    digits_only = re.sub(r"\D", "", phone)

    # Check if it's a valid length (10-15 digits)
    if len(digits_only) < 10 or len(digits_only) > 15:
        raise ValueError("Phone number must be between 10-15 digits")

    return phone


def validate_date_range(start_date: date, end_date: date | None) -> date | None:
    """Validate that end date is after start date."""
    if end_date and start_date > end_date:
        raise ValueError("End date must be after start date")
    return end_date


def validate_gpa(gpa: float | None) -> float | None:
    """Validate GPA is within reasonable range."""
    if gpa is not None and (gpa < 0.0 or gpa > 4.0):
        raise ValueError("GPA must be between 0.0 and 4.0")
    return gpa


def validate_email_format(email: str) -> str:
    """Additional email validation beyond Pydantic's EmailStr."""
    email_pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    if not re.match(email_pattern, email):
        raise ValueError("Invalid email format")
    return email.lower()


def validate_url_format(url: str | None) -> str | None:
    """Validate URL format and ensure it's accessible."""
    if not url:
        return url

    # Basic URL pattern validation
    url_pattern = r"^https?://(?:[-\w.])+(?:[:\d]+)?(?:/(?:[\w/_.])*(?:\?(?:[\w&=%.])*)?(?:#(?:\w*))?)?$"
    if not re.match(url_pattern, url):
        raise ValueError("Invalid URL format")

    return url


def validate_file_extension(filename: str, allowed_extensions: list[str]) -> str:
    """Validate file extension."""
    if not filename:
        raise ValueError("Filename cannot be empty")

    file_ext = filename.lower().split(".")[-1] if "." in filename else ""
    if f".{file_ext}" not in allowed_extensions:
        raise ValueError(
            f"File extension must be one of: {', '.join(allowed_extensions)}"
        )

    return filename


def validate_text_length(text: str, min_length: int = 1, max_length: int = 1000) -> str:
    """Validate text length and content."""
    if not text or not text.strip():
        raise ValueError("Text cannot be empty or whitespace only")

    text = text.strip()
    if len(text) < min_length:
        raise ValueError(f"Text must be at least {min_length} characters long")

    if len(text) > max_length:
        raise ValueError(f"Text cannot exceed {max_length} characters")

    return text


def validate_skills_list(skills: list[str]) -> list[str]:
    """Validate and clean skills list."""
    if not skills:
        return skills

    # Remove empty strings and duplicates
    cleaned_skills = []
    seen = set()

    for skill in skills:
        if isinstance(skill, str) and skill.strip():
            skill_clean = skill.strip().title()
            if skill_clean not in seen:
                cleaned_skills.append(skill_clean)
                seen.add(skill_clean)

    return cleaned_skills


def validate_experience_consistency(
    experience_list: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Validate consistency across work experience entries."""
    if not experience_list:
        return experience_list

    for exp in experience_list:
        # Check date consistency
        end_date = exp.get("end_date")
        is_current = exp.get("is_current", False)

        if is_current and end_date:
            raise ValueError("Current position cannot have an end date")

        if not is_current and not end_date:
            raise ValueError("Non-current position must have an end date")

        # Validate job title and company
        if not exp.get("job_title", "").strip():
            raise ValueError("Job title cannot be empty")

        if not exp.get("company", "").strip():
            raise ValueError("Company name cannot be empty")

    return experience_list


def handle_validation_error(
    error: ValidationError, model_name: str = ""
) -> ModelValidationError:
    """Convert Pydantic ValidationError to custom ModelValidationError."""
    error_details = []

    for error_item in error.errors():
        field_path = ".".join(str(loc) for loc in error_item["loc"])
        error_details.append(
            ValidationErrorDetail(
                field=field_path,
                message=error_item["msg"],
                invalid_value=error_item.get("input", "N/A"),
                error_type=error_item["type"],
            )
        )

    return ModelValidationError(errors=error_details, model_name=model_name)


def validate_session_id(session_id: str) -> str:
    """Validate session ID format."""
    if not session_id or not session_id.strip():
        raise ValueError("Session ID cannot be empty")

    # Check if it's a valid UUID format
    uuid_pattern = r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$"
    if not re.match(uuid_pattern, session_id.lower()):
        raise ValueError("Session ID must be a valid UUID")

    return session_id


def validate_processing_progress(progress: float) -> float:
    """Validate processing progress value."""
    if progress < 0.0 or progress > 1.0:
        raise ValueError("Progress must be between 0.0 and 1.0")
    return progress


class ValidationMixin:
    """Mixin class to add validation helpers to models."""

    @classmethod
    @classmethod
    def validate_and_create(cls, data: dict[str, Any]) -> "ValidationMixin":
        """Create instance with comprehensive validation."""
        try:
            return cls(**data)
        except ValidationError as e:
            raise handle_validation_error(e, cls.__name__) from e

    def validate_update(self, update_data: dict[str, Any]) -> "ValidationMixin":
        """Validate partial updates to the model."""
        try:
            # Create a copy of current data
            current_data = self.dict()
            current_data.update(update_data)

            # Validate the updated data
            return self.__class__(**current_data)
        except ValidationError as e:
            raise handle_validation_error(e, self.__class__.__name__) from e
