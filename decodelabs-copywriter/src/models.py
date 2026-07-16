"""
Data models for copywriting output validation.
"""

from pydantic import BaseModel, Field, validator
from typing import Optional, List
from enum import Enum

class Platform(str, Enum):
    """Supported platforms for copy generation."""
    LINKEDIN = "linkedin"
    INSTAGRAM = "instagram"
    EMAIL = "email"
    TWITTER = "twitter"
    BLOG = "blog"

class Tone(str, Enum):
    """Available tones for copywriting."""
    PROFESSIONAL = "professional"
    CASUAL = "casual"
    LUXURY = "luxury"
    HUMOROUS = "humorous"
    AUTHORITATIVE = "authoritative"
    EMPATHETIC = "empathetic"

class CopyRequest(BaseModel):
    """Input model for copy generation request."""
    product_name: str = Field(..., description="Name of the product")
    product_description: str = Field(..., description="Raw product description")
    platform: Platform = Field(..., description="Target platform")
    tone: Tone = Field(default=Tone.PROFESSIONAL, description="Desired tone")
    temperature: float = Field(default=0.7, ge=0.0, le=1.0, description="Creativity level")
    top_p: float = Field(default=0.9, ge=0.0, le=1.0, description="Nucleus sampling")
    max_length: Optional[int] = Field(default=200, description="Max output length")
    
    @validator('product_name')
    def validate_product_name(cls, v):
        """Ensure product name is not empty."""
        if not v or not v.strip():
            raise ValueError("Product name cannot be empty")
        return v.strip()

class CopyResponse(BaseModel):
    """Output model for generated copy."""
    platform: Platform
    tone: Tone
    headline: str = Field(..., description="Generated headline")
    body: str = Field(..., description="Main copy body")
    call_to_action: Optional[str] = Field(None, description="CTA if applicable")
    hashtags: Optional[List[str]] = Field(None, description="Relevant hashtags")
    
    class Config:
        json_schema_extra = {
            "example": {
                "platform": "linkedin",
                "tone": "professional",
                "headline": "Transform Your Workflow with AI",
                "body": "Our new AI tool revolutionizes how you work...",
                "call_to_action": "Book a demo today",
                "hashtags": ["#AI", "#Productivity", "#Innovation"]
            }
        }