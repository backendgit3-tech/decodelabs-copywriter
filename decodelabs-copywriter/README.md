# 🚀 Automated Copywriting & Tone Transformer

## 📋 Project Overview
**DecodeLabs Project 2** - An enterprise-grade copywriting engine that transforms raw product descriptions into platform-optimized marketing copy with controlled tone and creativity.

> **Built by:** Muhammad Ekremah | BSCS 5th Semester | Newports Institute, Karachi

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🎯 **Dynamic Prompt Templates** | Compile user variables into structured prompts with brand safety |
| 📱 **Multi-Platform Support** | LinkedIn, Instagram, Email, Twitter, Blog |
| 🎨 **Tone Control** | Professional, Casual, Luxury, Humorous, Authoritative, Empathetic |
| ⚙️ **Parameter Tuning** | Temperature (0.0-1.0) and Top_P (0.0-1.0) control |
| 📊 **Batch Processing** | Generate multiple copies at once from JSON input |
| 📁 **Structured Output** | JSON output with Pydantic validation |
| 🖥️ **CLI Interface** | Professional command-line tool with argparse |

---

## 🎬 Demo Video

> **[🎥 Watch the Demo Video](https://youtu.be/M-BPuZY7gwo?si=6FuWSiIMTkPAk41D)**
> 
> 

---

## 📸 Screenshots

### 1. LinkedIn - Professional Tone
![LinkedIn Professional](<img width="875" height="633" alt="Screenshot 2026-07-16 005757" src="https://github.com/user-attachments/assets/641c807d-8c67-4043-bbdb-b334052e4629" />
)
*Generated copy for LinkedIn with professional tone*

### 2. Instagram - Casual Tone
![Instagram Casual](screenshots/instagram_casual.png<img width="863" height="636" alt="Screenshot 2026-07-16 005845" src="https://github.com/user-attachments/assets/cbe0aec6-a6df-4d57-a627-b27fd3206072" />
)
 Generated copy for Instagram with casual tone*

### 3. Email - Authoritative Tone
![Email Authoritative](<img width="863" height="636" alt="Screenshot 2026-07-16 005845" src="https://github.com/user-attachments/assets/c32af9d2-380b-48d3-a59e-c6a9bede5659" />
)
 Generated copy for Email with authoritative tone*

### 4. Temperature Comparison
![Temperature Comparison](<img width="873" height="630" alt="Screenshot 2026-07-16 010135" src="https://github.com/user-attachments/assets/316d293c-13b3-4381-8052-6556341a7de8" />
)
 Low temperature (0.2) vs High temperature (0.9) output*

### 5. Batch Processing
![Batch Processing](<img width="867" height="216" alt="Screenshot 2026-07-16 012249" src="https://github.com/user-attachments/assets/d95d6afd-851b-4718-8266-33c0ef2afdf4" />
)
 Running batch processing with multiple products*

### 6. Error Handling
![Error Handling](screenshots/error_handling.png)
 Graceful error handling for invalid inputs*

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Groq API key (free)

### Installation

```bash
# Clone the repository
git clone https://github.com/backendgit3-tech/decodelabs-copywriter.git
cd decodelabs-copywriter

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

📖 Usage Guide
Single Copy Generation
Basic Usage
bash
python src/main.py -p "Product Name" -d "Product Description"
Full Control
bash
python src/main.py -p "AI Assistant" -d "AI-powered productivity tool" -l linkedin -t professional --temperature 0.7 --top_p 0.9
Platform Options
Platform	Flag	Example
LinkedIn	-l linkedin	Professional business copy
Instagram	-l instagram	Engaging visual copy
Email	-l email	Personal professional copy
Twitter	-l twitter	Concise punchy copy
Blog	-l blog	In-depth educational copy
Tone Options
Tone	Flag	Best For
Professional	-t professional	Business, B2B
Casual	-t casual	Social media, B2C
Luxury	-t luxury	Premium products
Humorous	-t humorous	Entertainment, viral
Authoritative	-t authoritative	Thought leadership
Empathetic	-t empathetic	Healthcare, support
📊 Batch Processing
1. Create batch_requests.json
json
[
  {
    "product_name": "AI Tool",
    "product_description": "AI-powered productivity tool",
    "platform": "linkedin",
    "tone": "professional"
  },
  {
    "product_name": "Smart Watch",
    "product_description": "Fitness tracking smartwatch",
    "platform": "instagram",
    "tone": "casual"
  }
]
2. Run Batch Command
bash
python src/main.py -b batch_requests.json -o batch_results.json
3. Output
text
✅ Generated 2 copies

1. [Headline for AI Tool]
2. [Headline for Smart Watch]
💾 Copy saved to: data/generated_copy/batch_20260716_143022.json
🧪 Testing
Test All Platforms and Tones
bash
# Test different combinations
python src/main.py -p "AI Assistant" -d "AI-powered productivity tool" -l linkedin -t professional
python src/main.py -p "Smart Watch" -d "Fitness tracking smartwatch" -l instagram -t casual
python src/main.py -p "Cloud Storage" -d "Secure enterprise storage" -l email -t authoritative
python src/main.py -p "Coffee Mug" -d "Temperature control mug" -l twitter -t humorous
python src/main.py -p "Luxury Watch" -d "Premium Swiss watch" -l instagram -t luxury
Test Temperature Control
bash
# Low temperature (more predictable)
python src/main.py -p "AI Assistant" -d "AI-powered productivity tool" --temperature 0.2

# High temperature (more creative)
python src/main.py -p "AI Assistant" -d "AI-powered productivity tool" --temperature 0.9
Test Verbose Mode
bash
python src/main.py -p "AI Assistant" -d "AI-powered productivity tool" -v
📁 Project Structure
text
decodelabs-copywriter/
├── src/
│   ├── __init__.py
│   ├── main.py              # CLI entry point
│   ├── copywriter.py        # Core generation logic
│   ├── prompt_builder.py    # Dynamic template compiler
│   ├── models.py            # Pydantic schemas
│   └── utils/
│       ├── __init__.py
│       └── rate_limiter.py
├── tests/
│   ├── __init__.py
│   ├── test_copywriter.py
│   └── test_prompt_builder.py
├── data/
│   └── generated_copy/      # Output storage
├── screenshots/             # Demo screenshots
├── batch_requests.json      # Batch processing example
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
🏆 Key Learnings
Skill	Description
Prompt Engineering	Dynamic template compilation with variable injection
Parameter Tuning	Temperature and Top_P for creativity control
Platform Optimization	Platform-specific copy requirements
Enterprise Patterns	CLI interfaces, batch processing, structured output
Pydantic Validation	Data quality with type checking
📊 Comparison: Project 1 vs Project 2
Aspect	Project 1	Project 2
Goal	Conversation	Content Generation
Input	User messages	Product info + parameters
Output	Chat responses	Structured copy
Memory	Conversation history	Platform-specific templates
Key Skill	State management	Prompt engineering
🔧 Technologies Used
Technology	Purpose
Python 3.11	Core programming language
Groq API	LLM inference (llama-3.3-70b-versatile)
Pydantic	Data validation and schemas
Argparse	Command-line interface
python-dotenv	Environment configuration
📦 Dependencies
text
python-dotenv==1.0.0
groq==0.4.2
pydantic==2.5.0
pytest==7.4.0
📬 Contact
Detail	Information
Name	Muhammad Ekremah
Batch	BSCS 5th Semester
Institute	Newports Institute, Karachi
GitHub	backendgit3-tech
Email	decodelabs.tech@gmail.com
📄 License
This project was built as part of the DecodeLabs Generative AI Internship 2026.

Built with ❤️ for DecodeLabs Internship 2026

