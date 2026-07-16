"""
Core copywriting engine with async support and error handling.
"""

import asyncio
import json
from typing import Dict, Any, List, Optional
from datetime import datetime
import os
from dotenv import load_dotenv
import httpx
from groq import Groq

from models import CopyRequest, CopyResponse, Platform, Tone
from prompt_builder import PromptBuilder

load_dotenv()

class CopyWriter:
    """
    Automated copywriting engine with enterprise features.
    """
    
    def __init__(self, provider: str = "groq", model: str = None):
        """
        Initialize the copywriter engine.
        
        Args:
            provider: API provider ('groq' or 'openai')
            model: Model name (auto-selected if None)
        """
        self.provider = provider
        self.model = model or self._get_default_model(provider)
        self.prompt_builder = PromptBuilder()
        self._initialize_client()
        
        # Configuration
        self.max_retries = 3
        self.rate_limit_delay = 0.5
        
        print(f"✅ CopyWriter initialized!")
        print(f"   📋 Provider: {provider}")
        print(f"   🤖 Model: {self.model}")
    
    def _get_default_model(self, provider: str) -> str:
        """Get default model based on provider."""
        if provider == "groq":
            return "llama-3.3-70b-versatile"
        elif provider == "openai":
            return "gpt-4-turbo-preview"
        else:
            raise ValueError(f"Unsupported provider: {provider}")
    
    def _initialize_client(self):
        """Initialize the API client."""
        if self.provider == "groq":
            api_key = os.getenv("GROQ_API_KEY")
            if not api_key:
                raise ValueError("GROQ_API_KEY not found in .env file")
            self.client = Groq(api_key=api_key)
        elif self.provider == "openai":
            from openai import OpenAI
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise ValueError("OPENAI_API_KEY not found in .env file")
            self.client = OpenAI(api_key=api_key)
        else:
            raise ValueError(f"Unsupported provider: {self.provider}")
    
    def generate_copy(
        self, 
        product_name: str,
        product_description: str,
        platform: str = "linkedin",
        tone: str = "professional",
        temperature: float = 0.7,
        top_p: float = 0.9,
        max_length: int = 200
    ) -> Dict[str, Any]:
        """
        Generate marketing copy for a product.
        
        Args:
            product_name: Name of the product
            product_description: Raw product description
            platform: Target platform ('linkedin', 'instagram', etc.)
            tone: Desired tone ('professional', 'casual', etc.)
            temperature: Creativity level (0.0-1.0)
            top_p: Nucleus sampling parameter
            max_length: Maximum output length
            
        Returns:
            Dict with generated copy
        """
        # Validate inputs
        if not product_name or not product_name.strip():
            raise ValueError("Product name is required")
        if not product_description or not product_description.strip():
            raise ValueError("Product description is required")
        
        # Build request
        request = {
            'product_name': product_name,
            'product_description': product_description,
            'platform': platform,
            'tone': tone,
            'temperature': temperature,
            'top_p': top_p,
            'max_length': max_length
        }
        
        # Build prompt
        prompt = self.prompt_builder.build_prompt(request)
        system_prompt = self.prompt_builder.build_system_prompt()
        
        try:
            # Make API call
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ],
                temperature=temperature,
                top_p=top_p,
                max_tokens=max_length
            )
            
            # Parse response
            generated_text = response.choices[0].message.content
            
            # Parse structured output
            parsed = self._parse_response(generated_text, platform, tone)
            
            return parsed
            
        except Exception as e:
            return {
                "error": str(e),
                "platform": platform,
                "tone": tone,
                "raw_response": generated_text if 'generated_text' in locals() else None
            }
    
    def _parse_response(
        self, 
        text: str, 
        platform: str,
        tone: str
    ) -> Dict[str, Any]:
        """
        Parse the generated text into structured fields.
        
        Note: In production, you'd use Pydantic + structured output.
        This is a simplified parsing approach.
        """
        lines = text.strip().split('\n')
        
        result = {
            'platform': platform,
            'tone': tone,
            'headline': '',
            'body': '',
            'call_to_action': '',
            'hashtags': []
        }
        
        # Simple parsing logic
        # In practice, you'd use more sophisticated parsing or structured output
        current_section = 'body'
        body_lines = []
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            # Detect sections
            lower_line = line.lower()
            if 'headline' in lower_line or 'title' in lower_line:
                # Remove prefix
                headline = line.split(':', 1)[-1] if ':' in line else line
                result['headline'] = headline.strip()
                current_section = 'body'
            elif 'call to action' in lower_line or 'cta' in lower_line:
                cta = line.split(':', 1)[-1] if ':' in line else line
                result['call_to_action'] = cta.strip()
                current_section = 'cta'
            elif 'hashtag' in lower_line:
                # Extract hashtags
                hashtags = [word for word in line.split() if word.startswith('#')]
                result['hashtags'] = hashtags
            else:
                # Body content
                if current_section == 'body':
                    body_lines.append(line)
        
        result['body'] = ' '.join(body_lines)
        
        # If no headline found, use first line
        if not result['headline'] and body_lines:
            result['headline'] = body_lines[0][:100]
        
        # If no CTA found, add default
        if not result['call_to_action']:
            result['call_to_action'] = "Learn more today!"
        
        return result
    
    def generate_batch(
        self, 
        requests: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """
        Generate copy for multiple products/combinations.
        
        Args:
            requests: List of generation requests
            
        Returns:
            List of generated copy dictionaries
        """
        results = []
        for req in requests:
            result = self.generate_copy(**req)
            results.append(result)
        return results
    
    def save_to_file(self, result: Dict[str, Any], filename: str = None):
        """
        Save generated copy to a JSON file.
        
        Args:
            result: Generated copy dictionary
            filename: Optional custom filename
        """
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            platform = result.get('platform', 'copy')
            filename = f"data/generated_copy/{platform}_{timestamp}.json"
        
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        
        with open(filename, 'w') as f:
            json.dump(result, f, indent=2)
        
        print(f"💾 Copy saved to: {filename}")
        return filename