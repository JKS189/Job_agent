"""
Helper functions for the Job Application Agent
"""

import json
import uuid
from datetime import datetime
from typing import List, Dict, Any
import re

def generate_application_id() -> str:
    """Generate unique application ID"""
    return f"APP-{datetime.now().strftime('%Y%m%d')}-{str(uuid.uuid4())[:8].upper()}"

def validate_email(email: str) -> bool:
    """Validate email address"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def parse_json_response(response: str) -> Dict[str, Any]:
    """Safely parse JSON response from LLM"""
    try:
        # Try to extract JSON from the response
        start = response.find('{')
        end = response.rfind('}') + 1
        if start != -1 and end > start:
            json_str = response[start:end]
            return json.loads(json_str)
    except json.JSONDecodeError:
        pass
    return {}

def format_skills_list(skills: List[str]) -> str:
    """Format skills list for display"""
    return ", ".join(skills) if skills else "None"

def calculate_match_percentage(matched: int, total: int) -> float:
    """Calculate match percentage"""
    if total == 0:
        return 0.0
    return round((matched / total) * 100, 2)

def safe_get_dict_value(data: Dict, key: str, default=None) -> Any:
    """Safely get dictionary value"""
    try:
        return data.get(key, default)
    except (AttributeError, TypeError):
        return default

if __name__ == "__main__":
    print("Testing helper functions...")
    print(f"Sample ID: {generate_application_id()}")
    print(f"Valid email: {validate_email('test@example.com')}")
    print(f"Invalid email: {validate_email('invalid-email')}")
