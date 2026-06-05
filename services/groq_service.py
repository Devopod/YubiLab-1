"""
Groq Service for Frontend - Fully Synchronous.
Direct Groq API integration for AI chat and agent features.
"""

import os
from groq import Groq
from typing import Dict, List, Generator


class GroqService:
    """Frontend Groq API service - SYNCHRONOUS only."""

    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY", "")
        self.default_model = os.getenv("GROQ_DEFAULT_MODEL", "openai/gpt-oss-120b")
        self.client = Groq(api_key=self.api_key) if self.api_key else None
        self.max_tokens = 8192

    def chat_completion(self, messages: List[Dict], model: str = None,
                        max_tokens: int = 8192, temperature: float = 0.3,
                        reasoning_effort: str = "medium") -> str:
        """Synchronous chat completion."""
        if not self.client:
            return "Error: Groq API key not configured"
        try:
            response = self.client.chat.completions.create(
                model=model or self.default_model,
                messages=messages,
                max_completion_tokens=min(max_tokens, self.max_tokens),
                temperature=temperature,
                reasoning_effort=reasoning_effort,
            )
            return response.choices[0].message.content if response.choices else ""
        except Exception as e:
            return f"Error: {str(e)}"

    def stream_completion(self, messages: List[Dict], model: str = None,
                          max_tokens: int = 8192, temperature: float = 0.3,
                          reasoning_effort: str = "medium") -> Generator[str, None, None]:
        """Synchronous streaming generator."""
        if not self.client:
            yield "Error: Groq API key not configured"
            return
        try:
            stream = self.client.chat.completions.create(
                model=model or self.default_model,
                messages=messages,
                max_completion_tokens=min(max_tokens, self.max_tokens),
                temperature=temperature,
                reasoning_effort=reasoning_effort,
                stream=True,
            )
            for chunk in stream:
                if chunk.choices and chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content
        except Exception as e:
            yield f"\n[Error: {str(e)}]"


groq_service = GroqService()
