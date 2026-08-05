# 🚀 Quick Start Guide - FREE Job Application Agent

## Requirements

- **Python 3.12+**
- **Ollama** (free local LLM)
- **Gmail Account** (for email sending - free tier)

---

## Step 1: Install Ollama (FREE Local LLM)

Ollama lets you run large language models locally on your machine, completely FREE.

### macOS/Linux
```bash
curl https://ollama.ai/install.sh | sh
```

### Windows
Download from: https://ollama.ai/download

### Docker
```bash
docker run -it -v ollama:/root/.ollama -p 11434:11434 ollama/ollama
```

---

## Step 2: Download a Free Model

After installing Ollama, open a terminal and run:

```bash
# Recommended (Fast, good quality) - 4.1 GB
ollama pull mistral

# Alternative (More capable, slower) - 3.8 GB  
ollama pull llama2

# Lightweight option - 1.7 GB
ollama pull neural-chat
```

Choose based on your computer's specs:
- **High-end machine**: mistral or llama2
- **Limited resources**: neural-chat

---

## Step 3: Start Ollama Server

Keep this running in a separate terminal:

```bash
ollama serve
```

You should see:
```
time=2024-01-15T10:30:00Z level=INFO msg="Listening on 127.0.0.1:11434"
```

---

## Step 4: Clone & Setup the Project

```bash
cd /path/to/Job_agent

# Create virtual environment
python3.12 -m venv venv
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt
```

---

## Step 5: Configure Environment

```bash
cp .env.template .env
```

Edit `.env` file:

```ini
# LLM Configuration
LLM_PROVIDER=ollama
LLM_MODEL=mistral
OLLAMA_BASE_URL=http://localhost:11434

# Gmail (free tier)
GMAIL_SENDER_EMAIL=your_email@gmail.com
GMAIL_CREDENTIALS_PATH=credentials.json
GMAIL_TOKEN_PATH=token.pickle

# Database
DATABASE_URL=sqlite:///data/job_tracker.db
```

---

## Step 6: Set Up Gmail API (Free)

### Get Credentials
1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Click "Create Project"
3. Search for "Gmail API" and enable it
4. Go to "Credentials" → "Create Credentials" → "OAuth 2.0 Desktop Application"
5. Download JSON credentials → Save as `credentials.json` in project root

### First Run
When you run the app, it will prompt you to authenticate with Gmail. Just follow the browser prompt.

---

## Step 7: Initialize & Test

```bash
python app.py
```

You should see:
```
============================================================
🤖 Job Application Agent
============================================================
✓ FREE & OPEN-SOURCE Resources Only
✓ Using FREE Local LLM: Ollama (mistral)
  Make sure Ollama is running at http://localhost:11434
✓ Embeddings: sentence-transformers/all-MiniLM-L6-v2
✓ Database: sqlite:///data/job_tracker.db
============================================================

Available Agents:
- input_agent: Accepts LinkedIn URL, Image, or Resume
- ocr_agent: Extracts text from job posting images
- linkedin_agent: Extracts LinkedIn job post text
- job_extractor_agent: Parses job info (Local LLM)
- resume_agent: Parses resume and extracts info (Local LLM)
- matcher_agent: Compares resume vs job (Embeddings)
- email_generator_agent: Creates personalized emails (Local LLM)
- email_sender_agent: Sends emails via Gmail API
- tracker_agent: Updates Excel and database
- followup_agent: Manages follow-up emails
```

---

## Usage Example

### Test LLM Connection

```python
from utils.llm_client import llm_client

# This should work if Ollama is running
response = llm_client.generate(
    prompt="What are the top 5 Python skills for a data scientist?",
    system_prompt="You are a helpful assistant."
)
print(response)
```

### Use in Your Workflow

```python
from agents import job_extractor_agent, matcher_agent
from utils import resume_agent

# Parse job posting (uses local Ollama - FREE)
job_data = job_extractor_agent.process(job_text)

# Parse resume
resume_data = resume_agent.process("resume.pdf")

# Match skills
match = matcher_agent.process(resume_data, job_data)
```

---

## Project Structure

```
Job_agent/
├── venv/                    # Python virtual environment
├── agents/                  # Modular agents (each has TODO)
├── utils/
│   ├── llm_client.py       # NEW: Ollama integration
│   ├── database.py
│   └── ...
├── data/                    # SQLite database
├── config.py               # Configuration (FREE only)
├── requirements.txt        # All free/open-source
├── .env.template          # No paid API keys required
└── README.md              # Full documentation
```

---

## Cost Breakdown

```
Ollama (Local LLM)         $0 ✓
EasyOCR                    $0 ✓
Playwright                 $0 ✓
SQLite                     $0 ✓
Gmail API (free tier)      $0 ✓
Sentence-Transformers     $0 ✓
FAISS                      $0 ✓
Streamlit                  $0 ✓

TOTAL COST: $0 per month ✓✓✓
```

---

## Troubleshooting

### Error: "Cannot connect to Ollama at http://localhost:11434"

**Solution:**
1. Make sure Ollama is running: `ollama serve`
2. In a new terminal, verify: `curl http://localhost:11434/api/tags`
3. Check if model is downloaded: `ollama pull mistral`

### Error: "Connection refused"

**Solution:**
```bash
# Kill existing Ollama process
pkill -f ollama

# Start fresh
ollama serve
```

### Low Memory / Slow Performance

**Solution:**
```bash
# Use smaller, faster model
ollama pull neural-chat

# Edit .env
LLM_MODEL=neural-chat
```

### Gmail Authentication Issues

**Solution:**
1. Delete `token.pickle` file
2. Run `python app.py` again
3. Follow the browser authentication popup
4. Grant permissions

---

## Performance Tips

1. **First Run**: First call to LLM will take 10-30 seconds (loading model into memory)
2. **Subsequent Calls**: Will be faster once model is in memory
3. **GPU Acceleration**: If you have NVIDIA GPU, install CUDA-enabled torch for faster embeddings
4. **Batch Processing**: Group similar jobs together to reuse LLM context

---

## Next Steps

1. ✅ Install Ollama and model
2. ✅ Configure .env file
3. ✅ Verify Gmail credentials
4. 📝 **Implement agent modules** (each has TODO markers in the code)
5. 🔗 **Build LangGraph workflow** to orchestrate agents
6. 🎨 **Create Streamlit UI** for user interaction

---

## Useful Resources

- **Ollama Docs**: https://github.com/ollama/ollama
- **Available Models**: https://ollama.ai/library
- **Gmail API**: https://developers.google.com/gmail/api
- **LangChain**: https://python.langchain.com
- **LangGraph**: https://github.com/langchain-ai/langgraph

---

## Local Privacy

✅ All LLM processing stays on your machine
✅ Resume never sent to external APIs
✅ Job data processed locally
✅ Only Gmail communication with Google (required for sending emails)

---

## Support

- Check logs: `tail -f data/logs/job_agent.log`
- Verify Ollama: `curl http://localhost:11434/api/tags`
- Test LLM: `python -c "from utils.llm_client import llm_client; print(llm_client.generate('test'))"`

**Everything is FREE and runs locally! 🎉**
