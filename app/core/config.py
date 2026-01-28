"""
Application configuration using Pydantic Settings.
"""

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings with environment variable support."""

    # Application Settings
    app_name: str = "AI Resume Builder"
    debug: bool = False
    allowed_origins: list[str] = ["http://localhost:3000", "http://localhost:8080"]

    # File Upload Settings
    max_file_size: int = Field(
        default=10 * 1024 * 1024, description="Max file size in bytes (10MB)"
    )
    allowed_extensions: list[str] = [".pdf", ".docx", ".txt"]
    upload_dir: str = "temp_uploads"

    # Session Settings
    session_timeout: int = Field(
        default=3600, description="Session timeout in seconds (1 hour)"
    )

    # AWS Bedrock Configuration
    aws_region: str = "us-east-1"
    bedrock_model_id: str = "anthropic.claude-3-sonnet-20240229-v1:0"
    aws_access_key_id: str = ""
    aws_secret_access_key: str = ""

    # Rate Limiting
    api_rate_limit: int = Field(default=100, description="API requests per hour per IP")
    scraping_rate_limit: float = Field(
        default=1.0, description="Web scraping requests per second"
    )

    # AI Processing Settings
    ai_timeout: int = Field(default=120, description="AI processing timeout in seconds")
    max_concurrent_requests: int = Field(
        default=10, description="Maximum concurrent AI requests"
    )

    # Web Scraping Settings
    user_agent: str = "AI-Resume-Builder/1.0 (Educational Purpose)"
    scraping_timeout: int = Field(
        default=30, description="Web scraping timeout in seconds"
    )

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


# Global settings instance
settings = Settings()
