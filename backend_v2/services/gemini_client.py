"""
Gemini LLM Client

Provides interface to Google's Gemini API for LLM inference.
Replaces the Ollama client with cloud-based Gemini API.
"""

import json
from typing import Optional, Dict, Any
import google.generativeai as genai
from backend_v2.config import GEMINI_API_KEY, GEMINI_MODEL


class GeminiClient:
    """Client for Google Gemini API inference"""
    
    def __init__(self, api_key: str = GEMINI_API_KEY, model: str = GEMINI_MODEL):
        self.api_key = api_key
        self.model_name = model
        self._configured = False
        self._configure()
    
    def _configure(self):
        """Configure the Gemini API with the API key"""
        if self.api_key:
            genai.configure(api_key=self.api_key)
            self._configured = True
        else:
            print("Warning: GEMINI_API_KEY not set. API calls will fail.")
    
    async def generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 2048
    ) -> str:
        """Generate a response from the LLM"""
        if not self._configured:
            return "Error: Gemini API key not configured. Set GEMINI_API_KEY environment variable."
        
        try:
            model = genai.GenerativeModel(
                model_name=self.model_name,
                system_instruction=system_prompt if system_prompt else None,
                generation_config=genai.GenerationConfig(
                    temperature=temperature,
                    max_output_tokens=max_tokens,
                )
            )
            
            response = await model.generate_content_async(prompt)
            return response.text
            
        except Exception as e:
            print(f"Gemini request failed: {e}")
            return f"Error: Could not connect to Gemini API. {str(e)}"
    
    async def generate_json(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: float = 0.3
    ) -> Dict[str, Any]:
        """Generate a JSON response from the LLM"""
        json_system = (system_prompt or "") + "\n\nIMPORTANT: Respond ONLY with valid JSON. No explanations or markdown."
        
        response = await self.generate(
            prompt=prompt,
            system_prompt=json_system,
            temperature=temperature
        )
        
        # Try to extract JSON from the response
        try:
            clean_response = response.strip()
            
            # Remove markdown code blocks if present (handles ```json ... ```)
            if "```" in clean_response:
                # Find content between first ``` and last ```
                parts = clean_response.split("```")
                for part in parts:
                    part = part.strip()
                    # Skip empty parts and language identifiers
                    if part.startswith("json"):
                        part = part[4:].strip()
                    if part.startswith("{") or part.startswith("["):
                        clean_response = part
                        break
            
            # Try to find JSON object or array in the response
            if not (clean_response.startswith("{") or clean_response.startswith("[")):
                # Look for JSON object in the response
                start_brace = clean_response.find("{")
                start_bracket = clean_response.find("[")
                if start_brace >= 0:
                    end_brace = clean_response.rfind("}")
                    if end_brace > start_brace:
                        clean_response = clean_response[start_brace:end_brace+1]
                elif start_bracket >= 0:
                    end_bracket = clean_response.rfind("]")
                    if end_bracket > start_bracket:
                        clean_response = clean_response[start_bracket:end_bracket+1]
            
            return json.loads(clean_response.strip())
        except json.JSONDecodeError as e:
            print(f"JSON parse error: {e}")
            print(f"Response was: {response[:500]}")
            return {"error": "Failed to parse JSON", "raw_response": response}
    
    async def check_connection(self) -> bool:
        """Check if Gemini API is accessible and the model is available"""
        if not self._configured:
            return False
        
        try:
            model = genai.GenerativeModel(model_name=self.model_name)
            response = await model.generate_content_async("Say 'OK' if you can hear me.")
            return response.text is not None
        except Exception as e:
            print(f"Gemini connection check failed: {e}")
            return False


# Singleton instance
gemini_client = GeminiClient()
