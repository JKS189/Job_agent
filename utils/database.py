"""
Database models for Job Application Tracker
Uses SQLAlchemy for ORM
"""

from sqlalchemy import create_engine, Column, Integer, String, DateTime, Float, Boolean, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from config import Config

Base = declarative_base()

class JobApplication(Base):
    """Model for tracking job applications"""
    __tablename__ = "job_applications"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    application_id = Column(String(50), unique=True, nullable=False)
    date_applied = Column(DateTime, default=datetime.utcnow)
    company = Column(String(255), nullable=False)
    role = Column(String(255), nullable=False)
    recruiter_name = Column(String(255))
    recruiter_email = Column(String(255), nullable=False)
    experience_required = Column(String(100))
    skills_required = Column(Text)  # JSON string
    skills_matched = Column(Text)  # JSON string
    skills_missing = Column(Text)  # JSON string
    resume_used = Column(String(255))
    match_score = Column(Float)  # 0-100
    email_subject = Column(String(255))
    email_body = Column(Text)
    email_status = Column(String(20))  # sent, draft, failed
    gmail_message_id = Column(String(255))
    linkedin_url = Column(String(500))
    applied_before = Column(Boolean, default=False)
    remarks = Column(Text)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<JobApplication(id={self.id}, company={self.company}, role={self.role})>"

class EmailLog(Base):
    """Model for logging email sending attempts"""
    __tablename__ = "email_logs"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    application_id = Column(String(50), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    recipient_email = Column(String(255), nullable=False)
    subject = Column(String(255))
    status = Column(String(20))  # sent, failed, pending
    error_message = Column(Text)
    gmail_message_id = Column(String(255))
    
    def __repr__(self):
        return f"<EmailLog(id={self.id}, application_id={self.application_id}, status={self.status})>"

class APICallLog(Base):
    """Model for logging API calls and costs"""
    __tablename__ = "api_call_logs"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    api_provider = Column(String(50))  # openai, gmail, etc
    model = Column(String(100))
    prompt = Column(Text)
    response = Column(Text)
    tokens_used = Column(Integer)
    cost = Column(Float)
    execution_time = Column(Float)  # in seconds
    error = Column(Text)
    
    def __repr__(self):
        return f"<APICallLog(id={self.id}, api_provider={self.api_provider}, cost={self.cost})>"

# Database initialization
def init_db():
    """Initialize database and create tables"""
    engine = create_engine(Config.DATABASE_URL, echo=Config.DEBUG)
    Base.metadata.create_all(engine)
    return engine

def get_session():
    """Get database session"""
    engine = init_db()
    Session = sessionmaker(bind=engine)
    return Session()

if __name__ == "__main__":
    init_db()
    print("✓ Database initialized successfully")
