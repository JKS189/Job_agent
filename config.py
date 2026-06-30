"""
Configuration file for Job Application Agent
Loads environment variables and provides centralized config
Uses only FREE and OPEN-SOURCE resources
"""

import os
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
load_dotenv()

class Config:
    """Base configuration class"""
    
    # Project paths
    BASE_DIR = Path(__file__).resolve().parent
    RESUMES_DIR = BASE_DIR / "resumes"
    TEMPLATES_DIR = BASE_DIR / "templates"
    DATA_DIR = BASE_DIR / "data"
    UPLOADS_DIR = BASE_DIR / "uploads"
    OUTPUT_DIR = BASE_DIR / "output"
    
    # Ensure directories exist
    for dir_path in [RESUMES_DIR, TEMPLATES_DIR, DATA_DIR, UPLOADS_DIR, OUTPUT_DIR]:
        dir_path.mkdir(exist_ok=True)
    
    # Application
    APP_NAME = os.getenv("APP_NAME", "Job Application Agent")
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    
    # LLM Configuration (FREE ALTERNATIVES - No OpenAI)
    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama")  # ollama, huggingface, local
    LLM_MODEL = os.getenv("LLM_MODEL", "mistral")  # mistral, llama2, neural-chat, etc.
    
    # Ollama Configuration (Local LLM - FREE)
    OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    
    # HuggingFace Configuration (Optional - Free tier available)
    HUGGINGFACE_API_KEY = os.getenv("HUGGINGFACE_API_KEY")
    HF_MODEL = os.getenv("HF_MODEL", "mistralai/Mistral-7B-Instruct-v0.1")
    
    # Embeddings (FREE & OPEN SOURCE)
    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
    EMBEDDING_DEVICE = os.getenv("EMBEDDING_DEVICE", "cpu")
    
    # Gmail API (FREE TIER)
    GMAIL_SENDER_EMAIL = os.getenv("GMAIL_SENDER_EMAIL")
    GMAIL_CREDENTIALS_PATH = os.getenv("GMAIL_CREDENTIALS_PATH", "credentials.json")
    GMAIL_TOKEN_PATH = os.getenv("GMAIL_TOKEN_PATH", "token.pickle")
    
    # Database
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///data/job_tracker.db")
    
    # Resume
    RESUME_PATH = os.getenv("RESUME_PATH", str(RESUMES_DIR / "resume.pdf"))
    
    # LinkedIn
    LINKEDIN_EMAIL = os.getenv("LINKEDIN_EMAIL")
    LINKEDIN_PASSWORD = os.getenv("LINKEDIN_PASSWORD")
    
    # File Paths
    TEMPLATES_PATH = os.getenv("TEMPLATES_PATH", str(TEMPLATES_DIR))
    OUTPUT_PATH = os.getenv("OUTPUT_PATH", str(OUTPUT_DIR))
    UPLOADS_PATH = os.getenv("UPLOADS_PATH", str(UPLOADS_DIR))
    
    @classmethod
    def validate(cls):
        """Validate essential configurations"""
        if not cls.GMAIL_SENDER_EMAIL:
            raise ValueError("GMAIL_SENDER_EMAIL is not set in .env file")
        
        if cls.LLM_PROVIDER == "ollama":
            print(f"✓ Using FREE Local LLM: Ollama ({cls.LLM_MODEL})")
            print(f"  Make sure Ollama is running at {cls.OLLAMA_BASE_URL}")
        elif cls.LLM_PROVIDER == "huggingface":
            print(f"✓ Using HuggingFace: {cls.HF_MODEL}")
        
        print(f"✓ Embeddings: {cls.EMBEDDING_MODEL}")
        print(f"✓ Database: {cls.DATABASE_URL}")

if __name__ == "__main__":
    Config.validate()
    print("\n✓ Configuration loaded successfully (FREE resources only)")

