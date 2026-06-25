"""
Constants for Job Application Agent
"""

# Skill matching thresholds
SKILL_MATCH_THRESHOLD = 0.6  # 60% match considered good
EXPERIENCE_MATCH_THRESHOLD = 0.5  # 50% match for experience

# Email settings
MAX_EMAIL_LENGTH = 180  # words
EMAIL_SUBJECT_MAX_LENGTH = 50  # characters

# OCR settings
OCR_CONFIDENCE_THRESHOLD = 0.5

# Rate limiting
API_RATE_LIMIT = 100  # requests per minute
EMAIL_RATE_LIMIT = 10  # emails per hour

# Retry settings
MAX_RETRIES = 3
RETRY_DELAY = 2  # seconds

# Match score breakdowns
SKILL_MATCH_WEIGHT = 0.4
EXPERIENCE_MATCH_WEIGHT = 0.3
EDUCATION_MATCH_WEIGHT = 0.2
PROJECT_MATCH_WEIGHT = 0.1

# Application statuses
APPLICATION_STATUS_DRAFT = "draft"
APPLICATION_STATUS_PENDING = "pending"
APPLICATION_STATUS_SENT = "sent"
APPLICATION_STATUS_REJECTED = "rejected"
APPLICATION_STATUS_APPROVED = "approved"

# Email statuses
EMAIL_STATUS_DRAFT = "draft"
EMAIL_STATUS_SCHEDULED = "scheduled"
EMAIL_STATUS_SENT = "sent"
EMAIL_STATUS_FAILED = "failed"

# Database
DB_ECHO = False  # Set to True for SQL debugging
