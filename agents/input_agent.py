"""
Input Agent - Accepts LinkedIn URL, Image, or Resume
"""

from typing import Dict, Any
from utils import app_logger

class InputAgent:
    """Handles input validation and preprocessing"""
    
    def __init__(self):
        self.logger = app_logger
    
    def process(self, **kwargs) -> Dict[str, Any]:
        """
        Process input
        Expected kwargs:
        - job_input: str (image path, LinkedIn URL, or job text)
        - resume: str (path to resume file)
        - input_type: str ('image', 'url', 'text')
        """
        try:
            self.logger.info(f"InputAgent processing: {kwargs}")
            
            result = {
                "status": "success",
                "data": kwargs,
                "errors": []
            }
            
            return result
        except Exception as e:
            self.logger.error(f"InputAgent error: {str(e)}")
            return {
                "status": "error",
                "errors": [str(e)]
            }

# Create instance
input_agent = InputAgent()
