# README.md

# 🤖 Job Application Agent

An intelligent, modular Python system that automates job application workflows using **FREE & OPEN-SOURCE** resources.

**✓ No Paid APIs Required** - Uses Ollama (local LLM), Open-source OCR, and free Gmail API tier.

## Features

- **Multi-Source Input**: Accept job information from LinkedIn URLs, images, or direct text
- **OCR & Web Scraping**: Extract job details from images (EasyOCR) and LinkedIn (Playwright)
- **Structured Data Extraction**: Parse job posts and resumes using local LLMs (Ollama/Mistral)
- **Intelligent Matching**: Compare resumes against job requirements using embeddings
- **Personalized Cold Emails**: Generate professional, tailored emails for each job
- **Gmail Integration**: Send emails with resume attachments (free tier)
- **Application Tracking**: Track all applications in Excel and SQLite database
- **Duplicate Detection**: Avoid applying to the same company/role multiple times
- **Follow-ups**: Automated follow-up email management
- **Comprehensive Logging**: Track all operations, execution times, and costs (always $0)

## FREE Technologies Used

| Component | Technology | Cost |
|-----------|-----------|------|
| LLM | Ollama (local) + Mistral/Llama2 | FREE |
| OCR | EasyOCR | FREE |
| Web Scraping | Playwright | FREE |
| Embeddings | Sentence-Transformers | FREE |
| Email | Gmail API (free tier) | FREE |
| Database | SQLite | FREE |
| Vector Search | FAISS CPU | FREE |
| Web Framework | Streamlit | FREE |

## Project Structure

```
job_agent/
├── app.py                  # Entry point
├── config.py              # Configuration (FREE resources only)
├── requirements.txt       # Dependencies (all free/open-source)
├── .env.template         # Environment variables (no paid API keys)
│
├── agents/               # Individual agent modules
│   ├── input_agent.py
│   ├── ocr_agent.py      # EasyOCR
│   ├── linkedin_agent.py # Playwright
│   ├── extractor_agent.py # Local LLM
│   ├── resume_agent.py    # Local LLM
│   ├── matcher_agent.py   # Embeddings
│   ├── email_agent.py     # Local LLM
│   ├── sender_agent.py    # Gmail API
│   ├── tracker_agent.py
│   └── followup_agent.py
│
├── utils/                # Utility modules
│   ├── llm_client.py     # Ollama/HuggingFace client
│   ├── database.py       # SQLAlchemy models
│   ├── prompts.py        # LLM prompts
│   ├── logger.py         # Logging
│   ├── helpers.py        # Helper functions
│   └── constants.py      # Constants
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

## Prerequisites

1. **Python 3.12+** (with venv)
2. **Ollama** (for local LLM) - Download from https://ollama.ai
3. **Gmail Account** (for email sending - free tier)

## Setup Instructions

### 1. Download & Install Ollama

```bash
# macOS/Linux
curl https://ollama.ai/install.sh | sh

# Or download from: https://ollama.ai
```

### 2. Pull a Free Model

```bash
ollama pull mistral      # Recommended: ~4.1GB
# OR
ollama pull llama2       # Alternative: ~3.8GB
# OR
ollama pull neural-chat  # Lightweight: ~1.7GB
```

### 3. Run Ollama in Background

```bash
ollama serve
# Leave this terminal running (Ollama will run on http://localhost:11434)
```

### 4. Create Python Virtual Environment

```bash
cd /path/to/Job_agent
python3.12 -m venv venv
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate     # Windows
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment

```bash
cp .env.template .env
# Edit .env with your Gmail settings
```

### 7. Set Up Gmail API (Free Tier)

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create a new project
3. Enable Gmail API
4. Create OAuth 2.0 credentials (Desktop application)
5. Download credentials.json and place in project root
6. On first run, you'll be prompted to authenticate

### 8. Initialize Database

```bash
python app.py
```

## Configuration (.env file)

```ini
# LLM Configuration (All FREE)
LLM_PROVIDER=ollama              # Use local Ollama
LLM_MODEL=mistral               # or llama2, neural-chat

# Ollama Server (runs locally on your machine)
OLLAMA_BASE_URL=http://localhost:11434

# Gmail (Free tier)
GMAIL_SENDER_EMAIL=your_email@gmail.com
GMAIL_CREDENTIALS_PATH=credentials.json
GMAIL_TOKEN_PATH=token.pickle

# Database (SQLite - FREE)
DATABASE_URL=sqlite:///data/job_tracker.db

# Embeddings (FREE & Open Source)
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
EMBEDDING_DEVICE=cpu
```

## Workflow Architecture

```
Input (URL/Image/Text)
    ↓
Extract Job Info (OCR/LinkedIn using FREE tools)
    ↓
Parse Job Details (Local LLM - Mistral/Llama2)
    ↓
Parse Resume (Local LLM + PyMuPDF)
    ↓
Calculate Match Score (FAISS + Embeddings)
    ↓
Generate Email (Local LLM)
    ↓
Human Approval (Optional)
    ↓
Send Email (Gmail Free Tier)
    ↓
Track Application (SQLite + Excel)
    ↓
Schedule Follow-ups
```

## Implementation Roadmap

### Phase 1: Core Setup ✅
- [x] Project structure
- [x] Configuration management (FREE resources only)
- [x] Database models (SQLite)
- [x] Utility modules
- [x] LLM client (Ollama/HuggingFace support)

### Phase 2: Agent Implementation
- [ ] Input Agent
- [ ] OCR Agent (EasyOCR)
- [ ] LinkedIn Agent (Playwright)
- [ ] Job Extractor (Local LLM)
- [ ] Resume Parser (PyMuPDF + Local LLM)
- [ ] Matcher Agent (Embeddings + FAISS)
- [ ] Email Generator (Local LLM)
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
- [ ] Cost tracking (always $0 ✓)

## Usage Example

```python
from utils.llm_client import llm_client

# Generate text with local LLM (FREE, runs on your machine)
response = llm_client.generate(
    prompt="Extract job requirements from this posting: ...",
    system_prompt="You are a job posting analyzer."
)

# Generate JSON response
json_response = llm_client.generate_json(
    prompt="Convert to JSON format...",
    system_prompt="Return valid JSON only."
)
```

## Database Schema

### job_applications
- Application metadata (company, role, email)
- Match scores and skill analysis
- Email status
- Application history and remarks

### email_logs
- Email sending records
- Delivery status
- Error tracking

### api_call_logs
- Operation tracking
- Execution times
- All operations are FREE

## Technologies

| Category | Technology | Type |
|----------|-----------|------|
| LLM | Ollama + Mistral | Open Source |
| OCR | EasyOCR | Open Source |
| Web Scraping | Playwright | Open Source |
| Embeddings | Sentence-Transformers | Open Source |
| Email | Gmail API | Free Tier |
| Database | SQLAlchemy + SQLite | Open Source |
| Data Processing | Pandas, PyMuPDF | Open Source |
| Vector Search | FAISS | Open Source |
| Web Framework | Streamlit | Open Source |
| Orchestration | LangChain + LangGraph | Open Source |

## Cost Breakdown

```
Ollama (Local LLM):        $0 (runs on your machine)
OCR (EasyOCR):             $0 (open source)
Web Scraping (Playwright): $0 (open source)
Embeddings:                $0 (open source)
Gmail API:                 $0 (free tier - 15 GB storage)
Database (SQLite):         $0 (local file)
Vector Search (FAISS):     $0 (open source)

TOTAL COST: $0 ✓
```

## Performance Tips

1. **Local LLM Speed**: Mistral is ~4GB and fast. Llama2 is slightly slower.
2. **CPU vs GPU**: Add `EMBEDDING_DEVICE=cuda` if you have NVIDIA GPU for faster embeddings
3. **Batch Processing**: Group similar jobs to reduce LLM calls
4. **Caching**: Cache job descriptions to avoid re-parsing
5. **Rate Limiting**: Gmail has rate limits (~500 emails/day free tier)

## Troubleshooting

### Ollama Connection Error
```
Error: Cannot connect to Ollama at http://localhost:11434
Solution: 
  1. Make sure Ollama is running in another terminal
  2. Run: ollama serve
  3. Pull a model: ollama pull mistral
```

### Gmail Authentication
```
Solution:
  1. Delete token.pickle file
  2. Run app again - it will prompt for Gmail login
  3. Follow the browser authentication flow
```

### Out of Memory
```
Solution:
  1. Use smaller model: ollama pull neural-chat
  2. Or: Set EMBEDDING_DEVICE=cpu (if using GPU)
  3. Process jobs in smaller batches
```

## Best Practices

1. **Batch Operations**: Group similar jobs together
2. **Resume Quality**: Keep your resume updated and well-formatted
3. **Email Personalization**: Review generated emails before sending
4. **Application Tracking**: Check your Excel sheet regularly
5. **Follow-up Timing**: Wait 7-14 days before follow-up emails
6. **Duplicate Prevention**: Always check existing applications
7. **Local First**: Keep all LLM processing local (faster + private)

## Privacy & Security

✓ All LLM processing happens locally on your machine
✓ No data sent to external APIs (except Gmail)
✓ SQLite database stored locally
✓ Resume stays on your machine
✓ Email credentials managed through OAuth 2.0

## Future Enhancements

- [ ] Multi-resume support
- [ ] Salary negotiation suggestions
- [ ] Interview preparation
- [ ] LinkedIn connection automation
- [ ] Offer comparison tool
- [ ] Personal branding optimization
- [ ] Advanced analytics dashboard

## Contributing

Each agent module has TODO markers. Start with Phase 2 implementation.

## License

MIT

## Support

For issues:
1. Check logs in `data/logs/`
2. Verify Ollama is running
3. Make sure .env is configured
4. Check Gmail credentials

**Remember: Everything runs locally and FREE! 🎉**

