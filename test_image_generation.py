#!/usr/bin/env python3
"""
Test script for image generation functionality
"""

import os
import sys
from dotenv import load_dotenv
from custom_tools import ImageGenerationTool

# Load environment variables
load_dotenv()

def test_image_generation():
    """Test the image generation tool."""
    print("🧪 Testing Image Generation Tool...")
    
    # Check if OpenAI API key is available
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("❌ OpenAI API key not found!")
        print("Please set OPENAI_API_KEY in your .env file")
        print("You can copy the content from env_template.txt to create a .env file")
        return False
    
    # Create the image generation tool
    image_tool = ImageGenerationTool()
    
    # Test prompt
    test_prompt = "A professional bakery storefront with warm lighting, fresh bread on display, and a welcoming atmosphere"
    
    print(f"📝 Testing with prompt: {test_prompt}")
    print("⏳ Generating image... (this may take a minute)")
    
    try:
        # Generate the image
        result = image_tool._run(
            prompt=test_prompt,
            style="professional",
            size="1024x1024"
        )
        
        print("\n📊 Result:")
        print(result)
        
        # Check if successful
        if "Image generated successfully" in result:
            print("\n✅ Image generation test successful!")
            print("📁 Check the 'generated_images' folder for the test image.")
            return True
        else:
            print("\n❌ Image generation failed!")
            return False
            
    except Exception as e:
        print(f"\n❌ Error during image generation: {str(e)}")
        return False

if __name__ == "__main__":
    success = test_image_generation()
    if success:
        print("\n🎉 Image generation is working correctly!")
    else:
        print("\n🔧 Please check your API key and try again.")
