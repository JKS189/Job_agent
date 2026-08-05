"""
LLM Client for Job Application Agent
Supports FREE alternatives: Ollama (local), HuggingFace (free tier)
No paid APIs required
"""

import requests
import json
from typing import Dict, Any, Optional
from config import Config
from utils import app_logger

class OllamaClient:
    """Client for local Ollama LLM"""
    
    def __init__(self):
        self.base_url = Config.OLLAMA_BASE_URL
        self.model = Config.LLM_MODEL
        self.logger = app_logger
    
    def generate(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """
        Generate response from Ollama
        Args:
            prompt: User prompt
            system_prompt: Optional system prompt
        Returns:
            Generated text response
        """
        try:
            url = f"{self.base_url}/api/generate"
            
            payload = {
                "model": self.model,
                "prompt": prompt,
                "stream": False,
                "temperature": 0.7,
                "top_k": 40,
                "top_p": 0.9,
            }
            
            if system_prompt:
                payload["system"] = system_prompt
            
            response = requests.post(url, json=payload, timeout=300)
            response.raise_for_status()
            
            data = response.json()
            self.logger.info(f"Ollama generated response ({self.model})")
            return data.get("response", "")
            
        except requests.exceptions.ConnectionError:
            error = f"Cannot connect to Ollama at {self.base_url}. Make sure Ollama is running."
            self.logger.error(error)
            raise RuntimeError(error)
        except Exception as e:
            self.logger.error(f"Ollama error: {str(e)}")
            raise

class HuggingFaceClient:
    """Client for HuggingFace API (free tier available)"""
    
    def __init__(self):
        self.api_key = Config.HUGGINGFACE_API_KEY
        self.model = Config.HF_MODEL
        self.logger = app_logger
        self.api_url = f"https://api-inference.huggingface.co/models/{self.model}"
    
    def generate(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """
        Generate response from HuggingFace API
        Args:
            prompt: User prompt
            system_prompt: Optional system prompt
        Returns:
            Generated text response
        """
        try:
            if not self.api_key:
                raise ValueError("HUGGINGFACE_API_KEY not set in .env")
            
            headers = {"Authorization": f"Bearer {self.api_key}"}
            
            full_prompt = f"{system_prompt}\n\n{prompt}" if system_prompt else prompt
            
            payload = {
                "inputs": full_prompt,
                "parameters": {
                    "max_new_tokens": 512,
                    "temperature": 0.7,
                    "top_p": 0.9,
                }
            }
            
            response = requests.post(self.api_url, headers=headers, json=payload, timeout=60)
            response.raise_for_status()
            
            data = response.json()
            self.logger.info(f"HuggingFace generated response ({self.model})")
            
            if isinstance(data, list) and len(data) > 0:
                return data[0].get("generated_text", "")
            return data.get("generated_text", "")
            
        except Exception as e:
            self.logger.error(f"HuggingFace error: {str(e)}")
            raise

class LLMClient:
    """
    Universal LLM Client - Routes to appropriate provider
    Supports Ollama (local, FREE) and HuggingFace (free tier)
    """
    
    def __init__(self):
        self.provider = Config.LLM_PROVIDER.lower()
        self.logger = app_logger
        
        if self.provider == "ollama":
            self.client = OllamaClient()
        elif self.provider == "huggingface":
            self.client = HuggingFaceClient()
        else:
            raise ValueError(f"Unsupported LLM provider: {self.provider}")
        
        self.logger.info(f"LLM Client initialized with provider: {self.provider}")
    
    def generate(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """Generate text using configured LLM"""
        return self.client.generate(prompt, system_prompt)
    
    def generate_json(self, prompt: str, system_prompt: Optional[str] = None) -> Dict[str, Any]:
        """Generate JSON response from LLM"""
        response = self.generate(prompt, system_prompt)
        try:
            # Try to extract JSON from response
            start = response.find('{')
            end = response.rfind('}') + 1
            if start != -1 and end > start:
                json_str = response[start:end]
                return json.loads(json_str)
        except json.JSONDecodeError:
            self.logger.warning("Could not parse JSON response from LLM")
        
        return {"raw_response": response}

# Create global LLM client instance
try:
    llm_client = LLMClient()
except Exception as e:
    print(f"⚠️  Warning: Could not initialize LLM client: {e}")
    print(f"   Provider: {Config.LLM_PROVIDER}")
    if Config.LLM_PROVIDER == "ollama":
        print(f"   Please ensure Ollama is running at {Config.OLLAMA_BASE_URL}")
        print(f"   Download from: https://ollama.ai")
        print(f"   Then run: ollama pull {Config.LLM_MODEL}")
    llm_client = None

if __name__ == "__main__":
    if llm_client:
        print("Testing LLM Client...")
        response = llm_client.generate("What is Python?", "You are a helpful assistant.")
        print(f"Response: {response[:100]}...")
    else:
        print("LLM Client not available")
