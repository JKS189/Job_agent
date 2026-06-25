# README.md

# 🤖 Job Application Agent

An intelligent, modular Python system that automates job application workflows using LLMs, browser automation, and email integration.

## Features

- **Multi-Source Input**: Accept job information from LinkedIn URLs, images, or direct text
- **OCR & Web Scraping**: Extract job details from images and LinkedIn using EasyOCR and Playwright
- **Structured Data Extraction**: Parse job posts and resumes into structured JSON using GPT
- **Intelligent Matching**: Compare resumes against job requirements using embeddings
- **Personalized Cold Emails**: Generate professional, tailored emails for each job
- **Gmail Integration**: Automatically send emails with resume attachments
- **Application Tracking**: Track all applications in Excel and SQLite database
- **Duplicate Detection**: Avoid applying to the same company/role multiple times
- **Follow-ups**: Automated follow-up email management
- **Comprehensive Logging**: Track all API calls, costs, and execution times

## Project Structure

```
job_agent/
├── app.py                  # Entry point
├── config.py              # Configuration management
├── requirements.txt       # Python dependencies
├── .env.template         # Environment variables template
│
├── agents/               # Individual agent modules
│   ├── input_agent.py
│   ├── ocr_agent.py
│   ├── linkedin_agent.py
│   ├── extractor_agent.py
│   ├── resume_agent.py
│   ├── matcher_agent.py
│   ├── email_agent.py
│   ├── sender_agent.py
│   ├── tracker_agent.py
│   └── followup_agent.py
│
├── utils/                # Utility modules
│   ├── database.py       # SQLAlchemy models
│   ├── prompts.py        # LLM prompts
│   ├── logger.py         # Logging configuration
│   ├── helpers.py        # Helper functions
│   └── constants.py      # Constants and settings
│
├── data/                 # Data storage
│   ├── Job_Applications.xlsx
│   └── job_tracker.db
│
├── resumes/              # Resume storage
├── templates/            # Email templates
├── uploads/              # Uploaded files
└── output/               # Generated outputs
```

## Setup Instructions

### 1. Create Virtual Environment

```bash
python3.12 -m venv venv
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate     # On Windows
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

```bash
cp .env.template .env
# Edit .env with your API keys and settings
```

### 4. Initialize Database

```bash
python app.py
```

## Configuration

Edit `.env` with the following:

- **OpenAI API**
  - `OPENAI_API_KEY`: Your OpenAI API key
  - `OPENAI_MODEL`: Model to use (gpt-4, gpt-3.5-turbo, etc.)

- **Gmail API**
  - `GMAIL_SENDER_EMAIL`: Email to send from
  - `GMAIL_CREDENTIALS_PATH`: Path to Gmail credentials JSON

- **Database**
  - `DATABASE_URL`: SQLite connection string

- **Resume**
  - `RESUME_PATH`: Path to your resume PDF

## Workflow Architecture

```
Input (URL/Image/Text)
    ↓
Extract Job Info (OCR/LinkedIn/Direct)
    ↓
Parse Job Details (GPT Extractor)
    ↓
Parse Resume (Resume Agent)
    ↓
Calculate Match Score (Matcher Agent)
    ↓
Generate Email (Email Agent)
    ↓
Human Approval (Optional)
    ↓
Send Email (Gmail)
    ↓
Track Application (Excel + DB)
    ↓
Schedule Follow-ups
```

## Implementation Roadmap

### Phase 1: Core Setup ✅
- [x] Project structure
- [x] Configuration management
- [x] Database models
- [x] Utility modules
- [ ] Virtual environment setup

### Phase 2: Agent Implementation
- [ ] Input Agent
- [ ] OCR Agent (EasyOCR)
- [ ] LinkedIn Agent (Playwright)
- [ ] Job Extractor (GPT)
- [ ] Resume Parser (PyMuPDF + GPT)
- [ ] Matcher Agent (Embeddings)
- [ ] Email Generator (GPT)
- [ ] Email Sender (Gmail API)

### Phase 3: Orchestration
- [ ] LangGraph workflow
- [ ] Duplicate checking
- [ ] Human approval interface
- [ ] Follow-up scheduling

### Phase 4: UI & Monitoring
- [ ] Streamlit dashboard
- [ ] Application history
- [ ] Analytics and reporting
- [ ] Cost tracking

## Usage

```python
from agents import (
    input_agent,
    ocr_agent,
    job_extractor_agent,
    resume_agent,
    matcher_agent,
    email_generator_agent,
    email_sender_agent,
)

# Example workflow
job_text = ocr_agent.process("path/to/job_image.png")
job_data = job_extractor_agent.process(job_text["raw_text"])
resume_data = resume_agent.process("path/to/resume.pdf")
match_analysis = matcher_agent.process(resume_data, job_data)
email = email_generator_agent.process(resume_data, job_data, match_analysis)
```

## API Integrations

- **OpenAI GPT**: Job/resume parsing, email generation
- **Gmail API**: Send emails with attachments
- **LinkedIn**: Web scraping via Playwright
- **Google Drive** (Optional): Resume storage

## Database Schema

### job_applications
- Application metadata (company, role, email)
- Match scores and skill analysis
- Email status and Gmail message ID
- Application history and remarks

### email_logs
- Email sending records
- Delivery status
- Error handling

### api_call_logs
- API usage tracking
- Cost calculation
- Performance metrics

## Technologies

- **LLM Framework**: LangChain + LangGraph
- **OCR**: EasyOCR or GPT Vision
- **Web Scraping**: Playwright
- **Email**: Gmail API
- **Database**: SQLAlchemy + SQLite
- **Data Processing**: Pandas, PyMuPDF
- **UI**: Streamlit
- **APIs**: OpenAI, Google

## Best Practices

1. **Batch Processing**: Group applications by similarity to reduce API calls
2. **Rate Limiting**: Respect Gmail and OpenAI rate limits
3. **Duplicate Prevention**: Always check before applying
4. **Email Personalization**: Mention specific skills and company details
5. **Error Handling**: Log all failures and allow retries
6. **Cost Monitoring**: Track token usage and API costs
7. **Approval Workflow**: Include human review before sending emails

## Error Handling

All agents return consistent error responses:

```python
{
    "status": "error",
    "errors": ["Error message here"]
}
```

## Logging

Logs are stored in `data/logs/` directory with separate files for each module.

## Future Enhancements

- [ ] Multi-resume support for different roles
- [ ] Salary negotiation suggestions
- [ ] Interview preparation materials
- [ ] LinkedIn connection requests after email
- [ ] Interview scheduling integration
- [ ] Offer comparison tool
- [ ] Personal branding optimization
- [ ] Networking recommendations

## Contributing

Each agent module has TODO markers for implementation. Start with Phase 2 agents.

## License

MIT

## Support

For issues or questions, check the logs in `data/logs/` directory.
