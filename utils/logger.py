"""
Logging configuration for Job Application Agent
"""

import logging
from config import Config
from pathlib import Path

def setup_logger(name: str) -> logging.Logger:
    """Configure logger for the application"""
    
    # Create logs directory
    logs_dir = Config.DATA_DIR / "logs"
    logs_dir.mkdir(exist_ok=True)
    
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, Config.LOG_LEVEL, logging.INFO))
    
    # File handler
    file_handler = logging.FileHandler(logs_dir / f"{name}.log")
    file_handler.setLevel(getattr(logging, Config.LOG_LEVEL, logging.INFO))
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(getattr(logging, Config.LOG_LEVEL, logging.INFO))
    
    # Formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger

# Main application logger
app_logger = setup_logger("job_agent")
