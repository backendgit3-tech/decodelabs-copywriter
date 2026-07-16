"""
Dynamic prompt template compiler with platform-specific constraints.
"""

from typing import Dict, Any

class PromptBuilder:
    """Compiles dynamic prompts with brand safety and platform constraints."""
    
    # Master instruction template with brand safety
    MASTER_TEMPLATE = """
You are a professional copywriter for a leading tech company. 
Your task is to create compelling, platform-optimized marketing copy.

BRAND GUIDELINES:
- Maintain a professional yet approachable tone
- Focus on benefits, not just features
- Use clear, concise language
- Never make false claims or exaggerate
- Always include a clear call-to-action

PLATFORM REQUIREMENTS:
{platform_requirements}

TONE GUIDELINES:
{tone_guidelines}

PRODUCT INFORMATION:
Product Name: {product_name}
Product Description: {product_description}

{additional_context}

Generate {platform} copy with {tone} tone. 
Output must include:
1. A compelling headline (max 10 words)
2. Main copy body ({max_length} words max)
3. Call-to-action (if applicable)
4. Relevant hashtags (3-5 for social platforms)

--- BEGIN GENERATION ---
"""
    
    PLATFORM_REQUIREMENTS = {
        "linkedin": """
- Professional, thought-leadership style
- 150-200 words ideal length
- Use industry-relevant terminology
- Focus on business value and ROI
- Professional hashtags (max 3)
""",
        "instagram": """
- Engaging, visual-first storytelling
- 50-100 words ideal length
- Use emojis strategically (max 3)
- Focus on lifestyle and emotional appeal
- 5-10 relevant hashtags
- Call-to-action for engagement
""",
        "email": """
- Professional yet personal
- 100-150 words ideal length
- Clear subject line
- Personalized greeting
- Strong call-to-action
- Contact information
""",
        "twitter": """
- Ultra-concise (max 280 characters total)
- Punchy, attention-grabbing opening
- Use 1-2 relevant hashtags
- Clear value proposition
- Direct call-to-action
""",
        "blog": """
- In-depth, educational style
- 500-800 words recommended
- Structured with headings
- Professional and authoritative
- Include key statistics or data points
- Strong conclusion and CTA
"""
    }
    
    TONE_GUIDELINES = {
        "professional": """
- Formal, business-appropriate language
- Use industry terminology correctly
- Focus on competence and reliability
- No slang or casual expressions
- Emphasize value and expertise
""",
        "casual": """
- Friendly, conversational language
- Use contractions and everyday vocabulary
- Relatable and approachable
- Sprinkle personality
- Create a personal connection
""",
        "luxury": """
- Sophisticated, premium language
- Use vivid, sensory descriptors
- Emphasize exclusivity and quality
- Create aspirational imagery
- Subtle, refined call-to-action
""",
        "humorous": """
- Witty and engaging
- Use appropriate humor (professional context)
- Includes clever wordplay
- Entertaining yet informative
- Memorable and shareable
""",
        "authoritative": """
- Confident, expert tone
- Use data and research backing
- Bold statements with support
- Decision-oriented language
- Establish credibility quickly
""",
        "empathetic": """
- Warm, understanding language
- Acknowledge customer challenges
- Focus on solutions and benefits
- Build emotional connection
- Create trust and rapport
"""
    }
    
    def __init__(self):
        """Initialize the prompt builder."""
        pass
    
    def build_prompt(self, request: Dict[str, Any]) -> str:
        """
        Compile the master template with user variables.
        
        Args:
            request: Dict containing product_name, product_description, 
                    platform, tone, temperature, top_p
            
        Returns:
            str: Compiled prompt ready for API
        """
        # Validate inputs
        product_name = request.get('product_name', '').strip()
        product_description = request.get('product_description', '').strip()
        
        if not product_name or not product_description:
            raise ValueError("Product name and description are required")
        
        # Get platform and tone (already strings from argparse)
        platform_str = request.get('platform', 'linkedin').lower()
        tone_str = request.get('tone', 'professional').lower()
        
        # Get platform requirements
        platform_requirements = self.PLATFORM_REQUIREMENTS.get(
            platform_str, 
            self.PLATFORM_REQUIREMENTS.get('linkedin', "")
        )
        
        # Get tone guidelines
        tone_guidelines = self.TONE_GUIDELINES.get(
            tone_str,
            self.TONE_GUIDELINES.get('professional', "")
        )
        
        # Additional context based on platform
        additional_context = ""
        if platform_str == "instagram":
            additional_context = """
Additional Context for Instagram:
- Make it visually descriptive
- Use emojis where appropriate
- Include relevant hashtags at the end
- Keep sentences short and punchy
"""
        elif platform_str == "email":
            additional_context = """
Additional Context for Email:
- Write a compelling subject line
- Personalize the greeting
- Structure with clear sections
- End with a signature
"""
        elif platform_str == "twitter":
            additional_context = """
Additional Context for Twitter:
- Make every character count
- Start with the hook
- Use line breaks for readability
- Keep hashtags minimal and relevant
"""
        elif platform_str == "blog":
            additional_context = """
Additional Context for Blog:
- Write an engaging title
- Use subheadings for structure
- Include examples or case studies
- End with a strong conclusion
"""
        
        # Compile the prompt
        prompt = self.MASTER_TEMPLATE.format(
            product_name=product_name,
            product_description=product_description,
            platform=platform_str,
            platform_requirements=platform_requirements,
            tone=tone_str,
            tone_guidelines=tone_guidelines,
            additional_context=additional_context,
            max_length=request.get('max_length', 200)
        )
        
        return prompt
    
    def build_system_prompt(self) -> str:
        """
        Build the system prompt for the model.
        """
        return """You are an expert copywriter at a leading marketing agency. 
Your specialty is creating compelling, platform-optimized content that 
drives engagement and conversions. You understand brand voice, audience 
psychology, and the nuances of each platform. You always maintain 
professional standards and produce high-quality, ready-to-use copy."""