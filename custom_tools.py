"""
Custom Tools for GotPrint Multi-Agent AI Workflow

This module contains specialized tools for print design recommendations,
color palette generation, and print material specifications.
"""

from crewai.tools import BaseTool
from typing import Dict, List, Any, Optional
from pydantic import Field
import json
import os
import base64
import requests
from datetime import datetime


class ImageGenerationTool(BaseTool):
    """Tool for generating actual images using OpenAI's DALL-E API."""
    
    name: str = "AI Image Generator"
    description: str = (
        "Generates actual images using OpenAI's DALL-E API based on detailed prompts. "
        "Creates high-quality, print-ready images for marketing materials."
    )
    
    def _run(self, prompt: str, style: str = "professional", size: str = "1024x1024") -> str:
        """
        Generate an actual image using DALL-E API.
        
        Args:
            prompt: Detailed image description
            style: Art style (professional, artistic, modern, etc.)
            size: Image size (1024x1024, 1792x1024, 1024x1792)
            
        Returns:
            JSON string with image URL and metadata
        """
        try:
            # Check if OpenAI API key is available
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                return json.dumps({
                    "error": "OpenAI API key not found. Please set OPENAI_API_KEY in your .env file",
                    "prompt": prompt,
                    "status": "failed"
                })
            
            # Enhance the prompt for better results
            enhanced_prompt = f"{prompt}, {style} style, high quality, professional, print-ready, no text overlay, clean design"
            
            # Prepare the API request
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }
            
            data = {
                "model": "dall-e-3",
                "prompt": enhanced_prompt,
                "size": size,
                "quality": "hd",
                "n": 1
            }
            
            # Make the API call
            response = requests.post(
                "https://api.openai.com/v1/images/generations",
                headers=headers,
                json=data,
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                image_url = result["data"][0]["url"]
                
                # Create a unique filename
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"generated_image_{timestamp}.png"
                
                # Download and save the image
                img_response = requests.get(image_url)
                if img_response.status_code == 200:
                    # Create images directory if it doesn't exist
                    os.makedirs("generated_images", exist_ok=True)
                    
                    # Save the image
                    image_path = os.path.join("generated_images", filename)
                    with open(image_path, "wb") as f:
                        f.write(img_response.content)
                    
                    return json.dumps({
                        "status": "success",
                        "image_url": image_url,
                        "local_path": image_path,
                        "filename": filename,
                        "prompt": enhanced_prompt,
                        "size": size,
                        "style": style,
                        "message": f"Image generated successfully! Saved as {filename}"
                    })
                else:
                    return json.dumps({
                        "error": "Failed to download generated image",
                        "status": "failed",
                        "prompt": prompt
                    })
            else:
                error_msg = response.json().get("error", {}).get("message", "Unknown error")
                return json.dumps({
                    "error": f"API Error: {error_msg}",
                    "status": "failed",
                    "prompt": prompt
                })
                
        except Exception as e:
            return json.dumps({
                "error": f"Exception occurred: {str(e)}",
                "status": "failed",
                "prompt": prompt
            })


class PrintDesignTool(BaseTool):
    """Tool for generating print design recommendations and specifications."""
    
    name: str = "Print Design Recommendation Tool"
    description: str = (
        "Provides professional print design recommendations including optimal sizes, "
        "paper types, color specifications, and layout guidelines for various print materials."
    )
    
    def _run(self, material_type: str, business_category: str = "general") -> str:
        """
        Generate print design recommendations.
        
        Args:
            material_type: Type of print material (flyer, brochure, business_card, etc.)
            business_category: Business category for targeted recommendations
            
        Returns:
            JSON string with design recommendations
        """
        # Define print specifications database
        print_specs = {
            "flyer": {
                "standard_sizes": ["A4 (8.27 × 11.69)", "A5 (5.83 × 8.27)", "Letter (8.5 × 11)"],
                "optimal_size": "A4 for maximum visibility",
                "paper_weight": "170-250 GSM for durability",
                "color_mode": "CMYK for print",
                "bleed": "3mm all sides",
                "safe_area": "5mm from edges",
                "layout_tips": [
                    "Use bold headline at top 1/3",
                    "Include hero image or graphic",
                    "Clear call-to-action in bottom section",
                    "Maintain visual hierarchy"
                ]
            },
            "brochure": {
                "standard_sizes": ["A4 Tri-fold", "A4 Bi-fold", "DL (99 × 210mm)"],
                "optimal_size": "A4 Tri-fold for comprehensive information",
                "paper_weight": "200-300 GSM for professional feel",
                "color_mode": "CMYK for print",
                "bleed": "3mm all sides",
                "safe_area": "5mm from edges",
                "layout_tips": [
                    "Front panel: Logo, headline, compelling image",
                    "Inside panels: Detailed information, benefits",
                    "Back panel: Contact info, call-to-action",
                    "Use panels to tell a story"
                ]
            },
            "business_card": {
                "standard_sizes": ["85 × 55mm (India)", "3.5 × 2 inches (US)"],
                "optimal_size": "85 × 55mm for Indian market",
                "paper_weight": "300-400 GSM for premium feel",
                "color_mode": "CMYK for print",
                "bleed": "2mm all sides",
                "safe_area": "3mm from edges",
                "layout_tips": [
                    "Front: Logo, name, title",
                    "Back: Contact details, social media",
                    "Keep design clean and readable",
                    "Use consistent brand colors"
                ]
            },
            "poster": {
                "standard_sizes": ["A3 (11.69 × 16.54)", "A2 (16.54 × 23.39)", "A1 (23.39 × 33.11)"],
                "optimal_size": "A2 for good visibility and cost balance",
                "paper_weight": "170-250 GSM for outdoor use",
                "color_mode": "CMYK for print",
                "bleed": "5mm all sides",
                "safe_area": "10mm from edges",
                "layout_tips": [
                    "Large, bold headline visible from distance",
                    "Minimal text, maximum impact",
                    "Strong visual element or image",
                    "Clear contact information or CTA"
                ]
            }
        }
        
        # Get specifications for the requested material type
        specs = print_specs.get(material_type.lower(), print_specs["flyer"])
        
        # Add business category specific recommendations
        category_colors = {
            "restaurant": ["Warm reds", "Golden yellows", "Earthy browns"],
            "bakery": ["Warm browns", "Cream whites", "Golden yellows"],
            "healthcare": ["Calming blues", "Clean whites", "Soft greens"],
            "technology": ["Modern blues", "Tech grays", "Accent orange"],
            "education": ["Trust blues", "Warm oranges", "Professional grays"],
            "fitness": ["Energetic reds", "Dynamic oranges", "Fresh greens"],
            "beauty": ["Elegant pinks", "Sophisticated purples", "Clean whites"],
            "finance": ["Trust blues", "Professional grays", "Accent gold"],
            "eco_friendly": ["Natural greens", "Earth browns", "Sky blues"],
            "general": ["Professional blues", "Neutral grays", "Accent colors"]
        }
        
        recommended_colors = category_colors.get(business_category.lower(), category_colors["general"])
        
        result = {
            "material_type": material_type,
            "business_category": business_category,
            "specifications": specs,
            "recommended_colors": recommended_colors,
            "typography": {
                "headline_fonts": ["Montserrat", "Poppins", "Roboto", "Open Sans"],
                "body_fonts": ["Source Sans Pro", "Lato", "Roboto", "PT Sans"],
                "accent_fonts": ["Playfair Display", "Merriweather", "Oswald"]
            },
            "color_psychology": {
                "red": "Energy, urgency, appetite",
                "blue": "Trust, reliability, professionalism",
                "green": "Growth, health, eco-friendly",
                "orange": "Enthusiasm, creativity, affordability",
                "purple": "Luxury, creativity, spirituality",
                "yellow": "Optimism, clarity, warmth"
            }
        }
        
        return json.dumps(result, indent=2)


class ColorPaletteTool(BaseTool):
    """Tool for generating professional color palettes for print materials."""
    
    name: str = "Color Palette Generator"
    description: str = (
        "Generates professional color palettes with CMYK values optimized for print production, "
        "including primary, secondary, and accent colors with accessibility considerations."
    )
    
    def _run(self, brand_personality: str, industry: str = "general") -> str:
        """
        Generate a professional color palette.
        
        Args:
            brand_personality: Brand personality (modern, elegant, energetic, etc.)
            industry: Industry type for context
            
        Returns:
            JSON string with color palette and specifications
        """
        # Define color palettes based on brand personality and industry
        palettes = {
            "modern_tech": {
                "primary": {"name": "Tech Blue", "hex": "#2563EB", "cmyk": "83,58,0,8"},
                "secondary": {"name": "Charcoal", "hex": "#374151", "cmyk": "0,0,0,75"},
                "accent": {"name": "Electric Orange", "hex": "#F97316", "cmyk": "0,55,95,2"},
                "neutral": {"name": "Cool Gray", "hex": "#F3F4F6", "cmyk": "4,2,4,0"},
                "text": {"name": "Deep Gray", "hex": "#111827", "cmyk": "0,0,0,90"}
            },
            "elegant_luxury": {
                "primary": {"name": "Royal Purple", "hex": "#7C3AED", "cmyk": "50,75,0,7"},
                "secondary": {"name": "Champagne Gold", "hex": "#D4AF37", "cmyk": "18,25,100,10"},
                "accent": {"name": "Cream White", "hex": "#FDF4FF", "cmyk": "1,3,0,0"},
                "neutral": {"name": "Warm Gray", "hex": "#78716C", "cmyk": "0,5,15,55"},
                "text": {"name": "Charcoal Black", "hex": "#1C1917", "cmyk": "0,0,0,85"}
            },
            "energetic_fitness": {
                "primary": {"name": "Vibrant Red", "hex": "#DC2626", "cmyk": "0,85,85,15"},
                "secondary": {"name": "Energy Orange", "hex": "#EA580C", "cmyk": "0,68,95,8"},
                "accent": {"name": "Fresh Green", "hex": "#16A34A", "cmyk": "70,0,100,25"},
                "neutral": {"name": "Light Gray", "hex": "#F9FAFB", "cmyk": "2,1,3,0"},
                "text": {"name": "Dark Charcoal", "hex": "#0F172A", "cmyk": "0,0,0,90"}
            },
            "natural_organic": {
                "primary": {"name": "Forest Green", "hex": "#059669", "cmyk": "75,0,65,40"},
                "secondary": {"name": "Earth Brown", "hex": "#92400E", "cmyk": "30,70,100,35"},
                "accent": {"name": "Sky Blue", "hex": "#0EA5E9", "cmyk": "65,25,0,8"},
                "neutral": {"name": "Natural Cream", "hex": "#FFFBEB", "cmyk": "0,2,8,0"},
                "text": {"name": "Deep Forest", "hex": "#14532D", "cmyk": "75,0,65,70"}
            },
            "professional_corporate": {
                "primary": {"name": "Corporate Blue", "hex": "#1E40AF", "cmyk": "85,65,0,30"},
                "secondary": {"name": "Steel Gray", "hex": "#6B7280", "cmyk": "0,0,0,55"},
                "accent": {"name": "Success Green", "hex": "#10B981", "cmyk": "60,0,65,25"},
                "neutral": {"name": "Clean White", "hex": "#FFFFFF", "cmyk": "0,0,0,0"},
                "text": {"name": "Rich Black", "hex": "#111827", "cmyk": "0,0,0,90"}
            }
        }
        
        # Select palette based on brand personality
        palette_key = f"{brand_personality.lower()}_{industry.lower()}"
        if palette_key not in palettes:
            # Find best match
            for key in palettes.keys():
                if brand_personality.lower() in key:
                    palette_key = key
                    break
            else:
                palette_key = "professional_corporate"  # Default fallback
        
        selected_palette = palettes[palette_key]
        
        result = {
            "palette_name": palette_key.replace("_", " ").title(),
            "brand_personality": brand_personality,
            "industry": industry,
            "colors": selected_palette,
            "usage_guidelines": {
                "primary": "Main brand color, use for headlines and key elements",
                "secondary": "Supporting color, use for subheadings and backgrounds",
                "accent": "Highlight color, use sparingly for CTAs and important details",
                "neutral": "Background and spacing color",
                "text": "Primary text color for readability"
            },
            "accessibility_notes": {
                "contrast_ratio": "Ensure 4.5:1 minimum contrast for text",
                "color_blind_friendly": "Test with color blindness simulators",
                "print_considerations": "Colors may appear different on screen vs print"
            },
            "print_specifications": {
                "color_mode": "CMYK for offset printing",
                "pantone_matching": "Consider Pantone colors for brand consistency",
                "paper_impact": "Colors appear different on coated vs uncoated paper"
            }
        }
        
        return json.dumps(result, indent=2)


class PrintProductionTool(BaseTool):
    """Tool for print production specifications and guidelines."""
    
    name: str = "Print Production Advisor"
    description: str = (
        "Provides detailed print production specifications, cost estimates, "
        "and technical requirements for professional printing."
    )
    
    def _run(self, material_type: str, quantity: int = 100, quality_level: str = "standard") -> str:
        """
        Generate print production specifications.
        
        Args:
            material_type: Type of print material
            quantity: Print quantity for cost estimation
            quality_level: Quality level (standard, premium, luxury)
            
        Returns:
            JSON string with production specifications
        """
        # Define production specifications
        production_specs = {
            "paper_options": {
                "standard": {
                    "weight": "170-200 GSM",
                    "finish": "Matte or Satin",
                    "cost_factor": 1.0
                },
                "premium": {
                    "weight": "250-300 GSM",
                    "finish": "Gloss or Premium Matte",
                    "cost_factor": 1.5
                },
                "luxury": {
                    "weight": "350+ GSM",
                    "finish": "Premium Gloss with Spot UV",
                    "cost_factor": 2.5
                }
            },
            "printing_methods": {
                "digital": {
                    "best_for": "Small quantities (1-500)",
                    "turnaround": "1-2 days",
                    "cost_per_unit": "Higher per unit, no setup cost"
                },
                "offset": {
                    "best_for": "Large quantities (500+)",
                    "turnaround": "3-7 days",
                    "cost_per_unit": "Lower per unit, setup cost required"
                }
            }
        }
        
        selected_specs = production_specs["paper_options"][quality_level]
        
        # Determine optimal printing method
        printing_method = "digital" if quantity < 500 else "offset"
        
        # Estimate costs (rough estimates in INR)
        base_costs = {
            "flyer": {"digital": 2, "offset": 1.5},
            "brochure": {"digital": 8, "offset": 6},
            "business_card": {"digital": 1, "offset": 0.75},
            "poster": {"digital": 15, "offset": 12}
        }
        
        base_cost = base_costs.get(material_type.lower(), base_costs["flyer"])[printing_method]
        total_cost = base_cost * quantity * selected_specs["cost_factor"]
        
        result = {
            "material_type": material_type,
            "quantity": quantity,
            "quality_level": quality_level,
            "recommended_specs": selected_specs,
            "printing_method": printing_method,
            "production_timeline": production_specs["printing_methods"][printing_method]["turnaround"],
            "estimated_cost": {
                "total": f"₹{total_cost:,.0f}",
                "per_unit": f"₹{total_cost/quantity:.2f}",
                "currency": "INR"
            },
            "technical_requirements": {
                "file_format": ["PDF", "AI", "EPS"],
                "resolution": "300 DPI minimum",
                "color_mode": "CMYK",
                "bleed": "3-5mm depending on size",
                "safe_area": "5-10mm from edges"
            },
            "quality_checklist": [
                "Check color accuracy on calibrated monitor",
                "Verify text readability at print size",
                "Ensure images are high resolution",
                "Review bleed and safe areas",
                "Test print on similar paper stock"
            ]
        }
        
        return json.dumps(result, indent=2)