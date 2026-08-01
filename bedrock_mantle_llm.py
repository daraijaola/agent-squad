#!/usr/bin/env python3
"""
Custom LLM wrapper for AWS Bedrock Mantle API
Bypasses LiteLLM's automatic Bedrock routing
"""

import os
import json
import requests
from typing import Any, Dict, List, Optional

class BedrockMantleLLM:
    """Custom LLM class for Bedrock Mantle API with Kimi K2.5"""
    
    def __init__(self, api_key: str = None, base_url: str = None, model: str = "moonshotai.kimi-k2.5"):
        self.api_key = api_key or os.environ.get("OPENAI_API_KEY")
        self.base_url = base_url or "https://bedrock-mantle.us-east-1.api.aws/v1"
        self.model = model
    
    def run(self, task: str, **kwargs) -> str:
        """Run the LLM with a task"""
        messages = [{"role": "user", "content": task}]
        return self.chat_completion(messages, **kwargs)
    
    def __call__(self, task: str, **kwargs) -> str:
        """Make the class callable"""
        return self.run(task, **kwargs)
    
    def chat_completion(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int = 4096,
        **kwargs
    ) -> str:
        """Call the Mantle API directly"""
        
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }
        
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens
        }
        
        # Add any additional kwargs
        payload.update(kwargs)
        
        response = requests.post(
            f"{self.base_url}/chat/completions",
            headers=headers,
            json=payload,
            timeout=60
        )
        
        response.raise_for_status()
        result = response.json()
        
        # Extract the content from the response
        if "choices" in result and len(result["choices"]) > 0:
            return result["choices"][0]["message"]["content"]
        
        return str(result)


# Test the wrapper
if __name__ == "__main__":
    llm = BedrockMantleLLM()
    result = llm.run("Say hi and confirm you are online")
    print("Result:", result)
