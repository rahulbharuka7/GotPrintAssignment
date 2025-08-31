"""
LLM Configuration Module for GotPrint AI Assistant

This module handles the configuration and initialization of Large Language Models
for use with CrewAI agents. Supports both OpenAI and Google Gemini providers.
"""

import os
from typing import Optional, Dict, Any
from dotenv import load_dotenv
from crewai import LLM

# Load environment variables
load_dotenv()

class LLMConfig:
    """Configuration class for managing LLM providers and settings."""
    
    def __init__(self):
        """Initialize LLM configuration with environment variables."""
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.gemini_api_key = os.getenv("GEMINI_API_KEY")
        self.openai_model = os.getenv("OPENAI_MODEL_NAME", "gpt-4o-mini")
        self.gemini_model = os.getenv("GEMINI_MODEL_NAME", "gemini-2.0-flash-exp")
        self.default_temperature = 0.7
        self.verbose = os.getenv("APP_VERBOSE", "true").lower() == "true"
    
    def get_openai_llm(self, 
                       model: Optional[str] = None, 
                       temperature: Optional[float] = None,
                       **kwargs) -> LLM:
        """
        Configure and return OpenAI LLM instance.
        
        Args:
            model: Specific OpenAI model to use
            temperature: Sampling temperature (0-2)
            **kwargs: Additional configuration parameters
            
        Returns:
            Configured LLM instance for OpenAI
            
        Raises:
            ValueError: If OpenAI API key is not provided
        """
        if not self.openai_api_key:
            raise ValueError(
                "OpenAI API key not found. Please set OPENAI_API_KEY in your .env file"
            )
        
        config = {
            "model": model or self.openai_model,
            "temperature": temperature or self.default_temperature,
            "api_key": self.openai_api_key,
        }
        
        # Add any additional configuration
        config.update(kwargs)
        
        return LLM(**config)
    
    def get_gemini_llm(self, 
                       model: Optional[str] = None, 
                       temperature: Optional[float] = None,
                       **kwargs) -> LLM:
        """
        Configure and return Google Gemini LLM instance.
        
        Args:
            model: Specific Gemini model to use
            temperature: Sampling temperature (0-2)
            **kwargs: Additional configuration parameters
            
        Returns:
            Configured LLM instance for Gemini
            
        Raises:
            ValueError: If Gemini API key is not provided
        """
        if not self.gemini_api_key:
            raise ValueError(
                "Gemini API key not found. Please set GEMINI_API_KEY in your .env file"
            )
        
        config = {
            "model": f"gemini/{model or self.gemini_model}",
            "temperature": temperature or self.default_temperature,
            "api_key": self.gemini_api_key,
        }
        
        # Add any additional configuration
        config.update(kwargs)
        
        return LLM(**config)
    
    def get_default_llm(self, provider: str = "openai") -> LLM:
        """
        Get the default LLM based on available API keys and provider preference.
        
        Args:
            provider: Preferred provider ("openai" or "gemini")
            
        Returns:
            Configured default LLM instance
        """
        if provider.lower() == "openai" and self.openai_api_key:
            return self.get_openai_llm()
        elif provider.lower() == "gemini" and self.gemini_api_key:
            return self.get_gemini_llm()
        elif self.openai_api_key:
            print("⚠️  Requested provider not available, falling back to OpenAI")
            return self.get_openai_llm()
        elif self.gemini_api_key:
            print("⚠️  OpenAI not available, using Gemini")
            return self.get_gemini_llm()
        else:
            raise ValueError(
                "No valid API keys found. Please set either OPENAI_API_KEY or GEMINI_API_KEY"
            )
    
    def get_model_info(self) -> Dict[str, Any]:
        """
        Return information about available models and configuration.
        
        Returns:
            Dictionary containing model availability and configuration info
        """
        return {
            "openai_available": bool(self.openai_api_key),
            "gemini_available": bool(self.gemini_api_key),
            "openai_model": self.openai_model,
            "gemini_model": self.gemini_model,
            "default_temperature": self.default_temperature,
            "verbose": self.verbose
        }

# Global configuration instance
llm_config = LLMConfig()

# Convenience functions for easy import
def get_openai_llm(**kwargs) -> LLM:
    """Get OpenAI LLM with default configuration."""
    return llm_config.get_openai_llm(**kwargs)

def get_gemini_llm(**kwargs) -> LLM:
    """Get Gemini LLM with default configuration."""
    return llm_config.get_gemini_llm(**kwargs)

def get_default_llm(provider: str = "openai") -> LLM:
    """Get default LLM with specified provider preference."""
    return llm_config.get_default_llm(provider)