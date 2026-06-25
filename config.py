"""
Configuration file for Job Application Agent
Loads environment variables and provides centralized config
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
    
    # OpenAI
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4")
    
    # Gmail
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
    
    # Anthropic (Optional)
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
    
    @classmethod
    def validate(cls):
        """Validate essential configurations"""
        if not cls.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is not set in .env file")
        if not cls.GMAIL_SENDER_EMAIL:
            raise ValueError("GMAIL_SENDER_EMAIL is not set in .env file")

if __name__ == "__main__":
    Config.validate()
    print("✓ Configuration loaded successfully")
