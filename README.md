# GotPrint Multi-Agent AI Workflow

A sophisticated multi-agent system built with CrewAI for creating comprehensive print material designs and content recommendations. This system simulates a collaborative team of specialists working together to deliver professional-quality print marketing materials.

##  Project Overview

This CrewAI-based system consists of four specialized AI agents that collaborate to transform user requirements into complete print-ready recommendations:

1. **Content Strategist** - Analyzes user requirements and develops marketing strategy
2. **Copywriter** - Creates compelling marketing copy and calls-to-action  
3. **Design Consultant** - Provides comprehensive design recommendations
4. **Image Prompt Engineer** - Generates AI image prompts for visual assets

##  Key Features

- **Multi-Agent Collaboration**: Specialized agents work together using CrewAI's delegation and communication capabilities
- **Dual LLM Support**: Compatible with both OpenAI GPT and Google Gemini models
- **Custom Tools**: Specialized tools for print design recommendations, color palettes, and production specs
- **YAML Configuration**: Clean, maintainable agent and task definitions
- **Print-Ready Output**: Professional specifications including CMYK colors, bleeds, and production guidelines
- **Cultural Sensitivity**: Tailored recommendations for Indian market and cultural context
- **Rich CLI Interface**: Beautiful command-line interface with progress tracking and formatted output

##  System Architecture

```
gotprint_ai_assistant/
├── main.py                 # Entry point with rich CLI interface
├── crew.py                 # CrewAI orchestration using @CrewBase pattern
├── config/
│   ├── agents.yaml         # Agent definitions and personalities
│   ├── tasks.yaml          # Task workflows and descriptions
│   └── llm_config.py       # LLM provider configuration
├── tools/
│   ├── custom_tools.py     # Print design and color palette tools
│   └── __init__.py
├── examples/
│   ├── test_cases.py       # Automated test cases
│   └── sample_outputs.md   # Example outputs for test cases
├── requirements.txt        # Python dependencies
├── .env                   # Environment variables (API keys)
└── README.md              # This file
```

## AI Image Generation

The GotPrint AI Assistant now includes **actual image generation** using OpenAI's DALL-E 3 API!

### Features:
- **Real Image Creation**: Generates actual images, not just prompts
- **Print-Ready Quality**: High-resolution images suitable for marketing materials
- **Brand-Aligned**: Images match your design recommendations and brand personality
- **Multiple Formats**: Square (1024x1024) and landscape (1792x1024) options
- **Professional Style**: Optimized for marketing and commercial use

### Requirements:
- OpenAI API key with DALL-E 3 access
- Images are automatically saved to the `generated_images/` folder

### Testing Image Generation:
```bash
python test_image_generation.py
```

## 🚀 Quick Start

### 1. Environment Setup

```bash
# Clone or create project directory
mkdir gotprint_ai_assistant
cd gotprint_ai_assistant

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configuration

Create a `.env` file with your API keys:

```env
# Choose your preferred LLM provider
OPENAI_API_KEY=your_openai_api_key_here
# OR
GEMINI_API_KEY=your_gemini_api_key_here

# Optional configuration
CREWAI_TELEMETRY_OPT_OUT=true
APP_VERBOSE=true
```

### 3. Run the Application

```bash
# Interactive mode
python main.py

# Or run specific tests
python examples/test_cases.py --test yoga
```

##  Agent Specifications

### Content Strategist
- **Role**: Senior Content Strategy Expert
- **Capabilities**: Market analysis, audience identification, strategic positioning
- **Tools**: Print Design Recommendation Tool
- **Specialization**: Cultural context, Indian market insights

### Copywriter  
- **Role**: Expert Marketing Copywriter
- **Capabilities**: Headlines, body copy, CTAs, persuasive messaging
- **Focus**: Direct response marketing, conversion optimization
- **Output**: 50-75 word descriptions, compelling headlines

### Design Consultant
- **Role**: Senior Print Design Consultant  
- **Capabilities**: Layout, color theory, typography, print production
- **Tools**: Color Palette Generator, Print Production Advisor
- **Expertise**: CMYK color management, print specifications

### Image Prompt Engineer
- **Role**: AI Image Generation Specialist
- **Capabilities**: Actual image generation using DALL-E 3, professional visual assets
- **Focus**: Commercial-quality visuals, brand consistency
- **Output**: Production-ready image specifications

##  Custom Tools

### PrintDesignTool
Provides professional print specifications including:
- Standard sizes for different materials (A4, A3, business cards)
- Paper weight recommendations (GSM)
- Bleed and safe area specifications
- Layout guidelines by material type

### ColorPaletteTool
Generates professional color palettes with:
- CMYK values for print production
- Brand personality-based recommendations
- Industry-specific color psychology
- Accessibility considerations

### PrintProductionTool
Offers production guidance including:
- Cost estimation based on quantity
- Printing method recommendations (digital vs offset)
- Timeline projections
- Technical file requirements

##  Test Cases

The system includes three comprehensive test cases as specified in the assignment:

### Test Case 1: Bakery Flyer
**Input**: "I need a flyer for my new bakery in Mumbai"

**Expected Output**:
- Strategic analysis of local bakery market
- Warm, appetizing copy with cultural relevance
- Golden/brown color palette with food photography
- A4 flyer specifications with optimal layout

### Test Case 2: Yoga Poster  
**Input**: "I want a print-ready poster for my yoga classes in Pune"

**Expected Output**:
- Wellness-focused positioning and messaging
- Calming, inclusive copy for all skill levels
- Sage green/purple palette with serene imagery
- A2 poster specifications for maximum visibility

### Test Case 3: Eco-Friendly Brochure
**Input**: "I need a brochure for my startup that makes eco-friendly kitchen products for Indian homes"

**Expected Output**:
- Sustainability-focused strategy and messaging
- Educational copy highlighting environmental benefits
- Natural green/brown palette with product photography
- Tri-fold brochure layout with comprehensive information

## 🔧 Technical Implementation

### CrewAI Integration
- Uses `@CrewBase` decorator pattern for clean organization
- Sequential process with context sharing between agents
- Memory and planning capabilities enabled
- Delegation allowed for content strategist

### LLM Configuration
- Automatic fallback between OpenAI and Gemini
- Configurable temperature and model selection
- Error handling for missing API keys
- Support for custom base URLs and parameters

### Error Handling
- Comprehensive exception handling in all modules
- Graceful degradation when tools fail
- User-friendly error messages
- Logging and debugging capabilities

##  Sample Output Structure

Each execution produces:

1. **Strategic Analysis** (Content Strategist)
   - Business context and objectives  
   - Target audience demographics
   - Tone and messaging strategy
   - Cultural considerations

2. **Marketing Copy** (Copywriter)
   - Primary headline with alternatives
   - Optimized body copy (50-75 words)
   - Compelling call-to-action
   - Supporting elements and taglines

3. **Design Recommendations** (Design Consultant)
   - Complete layout specifications
   - CMYK color palette with codes
   - Typography system and font choices
   - Print production requirements

4. **Visual Asset Prompts** (Image Prompt Engineer)
   - Detailed AI image generation prompts
   - Technical specifications for print
   - Style consistency guidelines
   - Brand alignment recommendations

##  Key Differentiators

1. **Production-Ready Output**: All recommendations include professional print specifications
2. **Cultural Intelligence**: Specialized knowledge of Indian market and cultural context
3. **Cost Optimization**: Tools provide cost estimates and production method recommendations
4. **Quality Assurance**: Built-in checklists and technical validation
5. **Scalable Architecture**: Modular design allows easy addition of new agents and capabilities

##  Advanced Features

- **Memory System**: Agents remember previous interactions for consistency
- **Planning Capability**: Crew can plan and adjust workflow based on complexity
- **Custom Tool Integration**: Extensible tool system for specialized functionality
- **Rich Output Formatting**: Beautiful CLI with progress tracking and organized results
- **Automated Testing**: Comprehensive test suite for validation

## Performance Optimization

- **Efficient Prompt Design**: Optimized prompts reduce token usage
- **Context Management**: Smart context sharing prevents information loss
- **Error Recovery**: Robust error handling maintains workflow continuity
- **Resource Management**: Configurable timeouts and iteration limits

##  Contributing

This system is designed for extensibility:

1. **Adding New Agents**: Create new agent definitions in `agents.yaml`
2. **Custom Tools**: Extend `custom_tools.py` with new capabilities
3. **Enhanced Workflows**: Modify `tasks.yaml` for new processes
4. **LLM Providers**: Add new providers in `llm_config.py`

##  License

This project is created for educational and demonstration purposes as part of a technical assignment.

---
