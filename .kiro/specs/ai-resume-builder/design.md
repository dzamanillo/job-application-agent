# AI Resume Builder - Design Document

## Architecture Overview

The AI Resume Builder follows a microservices-inspired architecture with clear separation between the web API, AI processing pipeline, and document generation services. The application is built as a stateless system that processes user inputs through a series of AI-powered transformations.

### System Components

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Frontend      │    │   FastAPI        │    │   AI Pipeline   │
│   (Web UI)      │◄──►│   Backend        │◄──►│   (Strands)     │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                              │                          │
                              ▼                          ▼
                       ┌──────────────────┐    ┌─────────────────┐
                       │   File Storage   │    │   AWS Bedrock   │
                       │   (Temporary)    │    │   (AI Models)   │
                       └──────────────────┘    └─────────────────┘
                              │
                              ▼
                       ┌──────────────────┐
                       │   PDF Generator  │
                       │   (WeasyPrint)   │
                       └──────────────────┘
```

## Technical Stack

### Backend Framework
- **FastAPI**: Modern, fast web framework with automatic API documentation
- **uv**: Fast Python package installer and resolver for dependency management
- **Pydantic**: Data validation and settings management using Python type annotations

### AI Integration
- **Strands Agents**: AI agent orchestration framework for complex workflows
- **FastMCP**: Model Context Protocol for standardized AI model interactions
- **AWS Bedrock**: Cloud-based AI model access (Claude, Titan, etc.)

### Document Processing
- **PyPDF2/pdfplumber**: PDF text extraction from uploaded resumes
- **python-docx**: DOCX file processing for Word documents
- **WeasyPrint**: HTML to PDF conversion for ATS-friendly output
- **Jinja2**: Template engine for document generation

### Web Scraping
- **httpx**: Async HTTP client for web requests
- **BeautifulSoup4**: HTML parsing and content extraction
- **selectolax**: Fast HTML parsing alternative for performance-critical operations

## Data Models

### Core Entities

```python
class UserResume(BaseModel):
    contact_info: ContactInfo
    summary: Optional[str]
    experience: List[WorkExperience]
    education: List[Education]
    skills: List[str]
    certifications: Optional[List[Certification]]

class JobPosting(BaseModel):
    title: str
    company: str
    description: str
    requirements: List[str]
    preferred_qualifications: List[str]
    url: Optional[str]

class CompanyInfo(BaseModel):
    name: str
    about: str
    values: List[str]
    culture_keywords: List[str]
    website_url: str

class OptimizedDocuments(BaseModel):
    resume: OptimizedResume
    cover_letter: CoverLetter
    gap_analysis: GapAnalysis
```

## AI Agent Workflow

### Agent Pipeline Design

The application uses Strands Agents to orchestrate a multi-step AI workflow:

```python
class ResumeOptimizationAgent:
    """Main orchestration agent for the resume optimization process"""

    async def process_application(
        self,
        resume: UserResume,
        job_posting: JobPosting,
        company_info: CompanyInfo
    ) -> OptimizedDocuments:
        # Coordinate sub-agents for specialized tasks
        pass

class ResumeAnalysisAgent:
    """Analyzes user resume and extracts structured information"""

class JobAnalysisAgent:
    """Processes job posting to identify key requirements"""

class CompanyResearchAgent:
    """Researches company information from web sources"""

class ResumeOptimizationAgent:
    """Optimizes resume content for specific job requirements"""

class CoverLetterAgent:
    """Generates personalized cover letters"""

class GapAnalysisAgent:
    """Identifies qualification gaps and provides recommendations"""
```

### Agent Coordination

1. **Parallel Analysis Phase**: Resume, job posting, and company research run concurrently
2. **Synthesis Phase**: Results are combined for document optimization
3. **Generation Phase**: Optimized resume and cover letter are created
4. **Review Phase**: Gap analysis and recommendations are generated

## API Design

### REST Endpoints

```python
# File Upload and Processing
POST /api/upload-resume
POST /api/process-job-posting
POST /api/research-company

# Document Generation
POST /api/generate-documents
GET /api/documents/{session_id}

# Interactive Editing
PUT /api/documents/{session_id}/resume
PUT /api/documents/{session_id}/cover-letter

# PDF Export
GET /api/export/{session_id}/resume.pdf
GET /api/export/{session_id}/cover-letter.pdf

# Utility
GET /api/health
GET /api/status/{session_id}
```

### Request/Response Models

```python
class DocumentGenerationRequest(BaseModel):
    resume_file: UploadFile
    job_posting_url: Optional[str]
    job_posting_text: Optional[str]
    company_website: Optional[str]

class DocumentGenerationResponse(BaseModel):
    session_id: str
    status: ProcessingStatus
    documents: Optional[OptimizedDocuments]
    processing_time: float
```

## Document Generation Pipeline

### Resume Optimization Process

1. **Content Analysis**: Extract and structure resume information
2. **Keyword Matching**: Identify relevant keywords from job posting
3. **Experience Prioritization**: Reorder experience based on relevance
4. **Skills Alignment**: Highlight skills that match job requirements
5. **Format Optimization**: Apply ATS-friendly formatting rules

### Cover Letter Generation Process

1. **Company Research Integration**: Incorporate company values and culture
2. **Role-Specific Customization**: Reference specific job requirements
3. **Experience Highlighting**: Connect user background to role needs
4. **Professional Tone**: Maintain appropriate business communication style

### PDF Generation Strategy

```python
class ATSFriendlyPDFGenerator:
    """Generates PDFs optimized for Applicant Tracking Systems"""

    def __init__(self):
        self.fonts = ["Arial", "Helvetica", "Calibri"]  # ATS-safe fonts
        self.formatting_rules = {
            "margins": "0.5in",
            "font_size": "11pt",
            "line_spacing": "1.15",
            "section_spacing": "12pt"
        }

    async def generate_resume_pdf(self, resume: OptimizedResume) -> bytes:
        # Convert structured resume to ATS-friendly PDF
        pass

    async def generate_cover_letter_pdf(self, cover_letter: CoverLetter) -> bytes:
        # Convert cover letter to professional PDF format
        pass
```

## Web Scraping Strategy

### Responsible Scraping Implementation

```python
class CompanyResearcher:
    """Handles company website research with rate limiting and respect for robots.txt"""

    def __init__(self):
        self.rate_limiter = RateLimiter(requests_per_second=1)
        self.user_agent = "AI-Resume-Builder/1.0 (Educational Purpose)"

    async def research_company(self, website_url: str) -> CompanyInfo:
        # Implement respectful web scraping
        # Check robots.txt
        # Apply rate limiting
        # Extract relevant company information
        pass
```

### Content Extraction Strategy

1. **Primary Targets**: About Us, Company Culture, Mission/Values pages
2. **Fallback Strategy**: Homepage content analysis if dedicated pages unavailable
3. **Content Processing**: AI-powered extraction of key themes and values
4. **Error Handling**: Graceful degradation when company info unavailable

## Security and Privacy

### Data Handling Principles

1. **Stateless Design**: No persistent storage of user data
2. **Temporary Files**: Automatic cleanup of uploaded files after processing
3. **Session Management**: Short-lived session tokens for document editing
4. **Input Validation**: Comprehensive validation of all user inputs

### Security Measures

```python
class SecurityConfig:
    MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
    ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt"}
    SESSION_TIMEOUT = 3600  # 1 hour
    RATE_LIMIT_REQUESTS = 100  # per hour per IP
```

## Performance Considerations

### Optimization Strategies

1. **Async Processing**: All I/O operations use async/await patterns
2. **Concurrent AI Calls**: Parallel processing of resume, job, and company analysis
3. **Caching**: Temporary caching of company research results during session
4. **Resource Limits**: Bounded processing time and memory usage

### Monitoring and Observability

```python
class PerformanceMetrics:
    """Track key performance indicators"""

    processing_time: float
    ai_model_calls: int
    document_generation_time: float
    pdf_generation_time: float
    error_rate: float
```

## Error Handling and Resilience

### Error Categories and Responses

1. **File Processing Errors**: Invalid format, corrupted files, size limits
2. **AI Model Errors**: Rate limits, model unavailability, timeout
3. **Web Scraping Errors**: Network issues, blocked requests, invalid URLs
4. **PDF Generation Errors**: Template issues, formatting problems

### Graceful Degradation

- Company research failure → Generate cover letter with generic approach
- Job posting extraction failure → Prompt user for manual input
- AI model timeout → Provide basic document templates with user guidance

## Testing Strategy

### Property-Based Testing Framework

The application will use **Hypothesis** for property-based testing to ensure correctness across diverse inputs.

### Correctness Properties

#### Property 1: Resume Information Preservation
**Validates: Requirements 4.3, 4.5**
```python
@given(user_resume=resume_strategy())
def test_resume_optimization_preserves_core_info(user_resume):
    """Optimized resume must preserve user's factual information"""
    optimized = optimize_resume(user_resume, sample_job_posting())

    assert optimized.contact_info == user_resume.contact_info
    assert all(exp in optimized.experience for exp in user_resume.experience)
    assert optimized.education == user_resume.education
```

#### Property 2: Job Keyword Integration
**Validates: Requirements 4.1, 4.2**
```python
@given(job_posting=job_posting_strategy(), user_resume=resume_strategy())
def test_keyword_integration_relevance(job_posting, user_resume):
    """Optimized resume should incorporate relevant job keywords"""
    optimized = optimize_resume(user_resume, job_posting)
    job_keywords = extract_keywords(job_posting.requirements)

    # Check that relevant keywords appear in optimized resume
    resume_text = serialize_resume_text(optimized)
    relevant_keywords = find_matching_keywords(job_keywords, user_resume)

    for keyword in relevant_keywords:
        assert keyword.lower() in resume_text.lower()
```

#### Property 3: ATS PDF Compliance
**Validates: Requirements 8.1, 8.2**
```python
@given(resume=optimized_resume_strategy())
def test_pdf_ats_compliance(resume):
    """Generated PDFs must be ATS-parseable"""
    pdf_bytes = generate_resume_pdf(resume)
    extracted_text = extract_pdf_text(pdf_bytes)

    # Verify text extraction works (ATS requirement)
    assert len(extracted_text.strip()) > 0

    # Verify standard fonts are used
    pdf_fonts = extract_pdf_fonts(pdf_bytes)
    ats_safe_fonts = {"Arial", "Helvetica", "Calibri", "Times"}
    assert all(font in ats_safe_fonts for font in pdf_fonts)
```

#### Property 4: Company Information Integration
**Validates: Requirements 5.2, 5.3**
```python
@given(company_info=company_info_strategy(), user_resume=resume_strategy())
def test_cover_letter_company_integration(company_info, user_resume):
    """Cover letter must naturally incorporate company information"""
    cover_letter = generate_cover_letter(user_resume, sample_job_posting(), company_info)

    # Company name should appear in cover letter
    assert company_info.name in cover_letter.content

    # At least one company value should be referenced
    company_keywords = [value.lower() for value in company_info.values]
    cover_letter_lower = cover_letter.content.lower()
    assert any(keyword in cover_letter_lower for keyword in company_keywords)
```

#### Property 5: Gap Analysis Completeness
**Validates: Requirements 6.1, 6.2**
```python
@given(job_posting=job_posting_strategy(), user_resume=resume_strategy())
def test_gap_analysis_completeness(job_posting, user_resume):
    """Gap analysis must identify all missing qualifications"""
    gap_analysis = analyze_qualification_gaps(user_resume, job_posting)

    user_skills = set(skill.lower() for skill in user_resume.skills)
    required_skills = set(extract_skills_from_requirements(job_posting.requirements))

    missing_skills = required_skills - user_skills
    identified_gaps = set(gap.skill.lower() for gap in gap_analysis.missing_skills)

    # All missing skills should be identified
    assert missing_skills.issubset(identified_gaps)
```

### Test Data Strategies

```python
# Hypothesis strategies for generating test data
@composite
def resume_strategy(draw):
    return UserResume(
        contact_info=draw(contact_info_strategy()),
        experience=draw(lists(work_experience_strategy(), min_size=1, max_size=5)),
        education=draw(lists(education_strategy(), min_size=1, max_size=3)),
        skills=draw(lists(text(min_size=3, max_size=20), min_size=3, max_size=15))
    )

@composite
def job_posting_strategy(draw):
    return JobPosting(
        title=draw(text(min_size=10, max_size=100)),
        company=draw(text(min_size=5, max_size=50)),
        requirements=draw(lists(text(min_size=10, max_size=200), min_size=3, max_size=10))
    )
```

## Deployment Architecture

### Container Strategy

```dockerfile
FROM python:3.11-slim

# Install uv for fast dependency management
RUN pip install uv

# Copy dependency files
COPY pyproject.toml uv.lock ./

# Install dependencies
RUN uv sync --frozen

# Copy application code
COPY . .

# Run application
CMD ["uv", "run", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Environment Configuration

```python
class Settings(BaseSettings):
    # AWS Bedrock Configuration
    aws_region: str = "us-east-1"
    bedrock_model_id: str = "anthropic.claude-3-sonnet-20240229-v1:0"

    # Application Settings
    max_file_size: int = 10 * 1024 * 1024
    session_timeout: int = 3600

    # Rate Limiting
    scraping_rate_limit: float = 1.0  # requests per second
    api_rate_limit: int = 100  # requests per hour

    class Config:
        env_file = ".env"
```

This design provides a robust, scalable foundation for the AI Resume Builder application while maintaining focus on user privacy, ATS compliance, and reliable AI-powered document generation.
