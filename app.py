"""
Main Application Entry Point
Job Application Agent - Automated job application workflow using LangGraph
"""

import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from config import Config
from utils import app_logger, init_db
import agents

def main():
    """Main application entry point"""
    
    app_logger.info(f"Starting {Config.APP_NAME}")
    
    try:
        # Initialize database
        app_logger.info("Initializing database...")
        init_db()
        app_logger.info("✓ Database initialized")
        
        # Validate configuration
        Config.validate()
        app_logger.info("✓ Configuration validated")
        
        # Print startup info
        print("\n" + "="*60)
        print(f"🤖 {Config.APP_NAME}")
        print("="*60)
        print(f"Environment: {'DEBUG' if Config.DEBUG else 'PRODUCTION'}")
        print(f"Database: {Config.DATABASE_URL}")
        print(f"Model: {Config.OPENAI_MODEL}")
        print("="*60 + "\n")
        
        app_logger.info("Application started successfully")
        
        # TODO: Implement main workflow orchestration with LangGraph
        # For now, just print available agents
        print("Available Agents:")
        print("- input_agent: Accepts LinkedIn URL, Image, or Resume")
        print("- ocr_agent: Extracts text from job posting images")
        print("- linkedin_agent: Extracts LinkedIn job post text")
        print("- job_extractor_agent: Parses and extracts structured job info")
        print("- resume_agent: Parses resume and extracts structured info")
        print("- matcher_agent: Compares resume against job requirements")
        print("- email_generator_agent: Creates personalized cold emails")
        print("- email_sender_agent: Sends emails via Gmail API")
        print("- tracker_agent: Updates Excel and database")
        print("- followup_agent: Manages follow-up emails\n")
        
        print("Next Steps:")
        print("1. Copy .env.template to .env and fill in your API keys")
        print("2. Implement individual agent modules (each has TODO markers)")
        print("3. Set up LangGraph workflow orchestration")
        print("4. Build Streamlit interface for user interactions\n")
        
    except Exception as e:
        app_logger.error(f"Application startup error: {str(e)}")
        print(f"❌ Error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
