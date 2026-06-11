"""Local LLM integration with Ollama."""
from typing import Optional
import requests
from src.config import (
    OLLAMA_BASE_URL,
    OLLAMA_MODEL,
    LLM_TEMPERATURE,
    LLM_MAX_TOKENS,
    LLM_TOP_P,
)


class OllamaLLM:
    """Interface for Ollama local LLM."""

    def __init__(
        self,
        base_url: str = OLLAMA_BASE_URL,
        model: str = OLLAMA_MODEL,
        temperature: float = LLM_TEMPERATURE,
        max_tokens: int = LLM_MAX_TOKENS,
        top_p: float = LLM_TOP_P,
    ):
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.top_p = top_p

    def is_available(self) -> bool:
        """Check if Ollama server is running."""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            return response.status_code == 200
        except Exception as e:
            print(f"Ollama connection error: {e}")
            return False

    def generate(self, prompt: str, stream: bool = False) -> str:
        """Generate text using the LLM."""
        if not self.is_available():
            raise ConnectionError(
                f"Could not connect to Ollama at {self.base_url}. "
                "Make sure Ollama is running: ollama serve"
            )

        url = f"{self.base_url}/api/generate"
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": stream,
            "temperature": self.temperature,
            "top_p": self.top_p,
        }

        response = requests.post(url, json=payload, stream=stream, timeout=60)
        response.raise_for_status()

        if stream:
            full_response = ""
            for line in response.iter_lines():
                if line:
                    import json
                    chunk = json.loads(line)
                    if "response" in chunk:
                        full_response += chunk["response"]
            return full_response
        else:
            import json
            result = json.loads(response.text)
            return result.get("response", "").strip()

    def chat(self, messages: list, stream: bool = False) -> str:
        """Generate chat response (if supported by model)."""
        if not self.is_available():
            raise ConnectionError(
                f"Could not connect to Ollama at {self.base_url}. "
                "Make sure Ollama is running: ollama serve"
            )

        url = f"{self.base_url}/api/chat"
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": stream,
            "temperature": self.temperature,
            "top_p": self.top_p,
        }

        response = requests.post(url, json=payload, stream=stream, timeout=60)
        response.raise_for_status()

        if stream:
            full_response = ""
            for line in response.iter_lines():
                if line:
                    import json
                    chunk = json.loads(line)
                    if "message" in chunk and "content" in chunk["message"]:
                        full_response += chunk["message"]["content"]
            return full_response
        else:
            import json
            result = json.loads(response.text)
            return result.get("message", {}).get("content", "").strip()

    def list_models(self) -> list:
        """List available models."""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            response.raise_for_status()
            import json
            data = response.json()
            return [m.get("name", "") for m in data.get("models", [])]
        except Exception as e:
            print(f"Error listing models: {e}")
            return []
