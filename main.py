"""
GotPrint Multi-Agent AI Assistant - Main Application

This is the main entry point for the GotPrint AI Assistant.
It provides a command-line interface for users to input their requirements
and receive comprehensive print material recommendations.
"""

import os
import sys
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.text import Text
from rich.table import Table
from crew import GotPrintCrew
from llm_config import llm_config

# Add project root to path for imports
project_root = Path(__file__).parent
sys.path.append(str(project_root))

console = Console()

def display_welcome():
    """Display welcome message and application info."""
    welcome_text = Text()
    welcome_text.append("🎨 GotPrint AI Assistant\n", style="bold cyan")
    welcome_text.append("Multi-Agent Print Design Workflow\n", style="bold")
    welcome_text.append("\nPowered by CrewAI • OpenAI/Gemini LLM", style="dim")
    welcome_text.append("\n✨ Now with AI Image Generation!", style="bold green")
    
    panel = Panel(
        welcome_text,
        title="Welcome",
        border_style="cyan",
        padding=(1, 2)
    )
    console.print(panel)

def display_model_info():
    """Display current LLM configuration."""
    model_info = llm_config.get_model_info()
    
    table = Table(title="🤖 LLM Configuration", show_header=False)
    table.add_column("Setting", style="cyan")
    table.add_column("Value", style="white")
    
    if model_info["openai_available"]:
        table.add_row("OpenAI Model", f"✅ {model_info['openai_model']}")
    else:
        table.add_row("OpenAI Model", "❌ Not configured")
        
    if model_info["gemini_available"]:
        table.add_row("Gemini Model", f"✅ {model_info['gemini_model']}")
    else:
        table.add_row("Gemini Model", "❌ Not configured")
    
    table.add_row("Temperature", str(model_info["default_temperature"]))
    table.add_row("Verbose Mode", "✅" if model_info["verbose"] else "❌")
    
    console.print(table)

def display_examples():
    """Display example inputs to help users."""
    examples = [
        "I need a flyer for my new bakery in Mumbai",
        "I want a poster for my yoga classes in Pune", 
        "Create a brochure for my startup that makes eco-friendly kitchen products for Indian homes",
        "I need business cards for my freelance graphic design service",
        "Design a poster for my restaurant's grand opening event"
    ]
    
    console.print("\n💡 [bold cyan]Example Inputs:[/bold cyan]")
    for i, example in enumerate(examples, 1):
        console.print(f"   {i}. {example}")

def get_user_input():
    """Get user input for print material requirements."""
    console.print("\n" + "="*60)
    console.print("📝 [bold green]Describe your print material requirements:[/bold green]")
    console.print("   Tell us about your business, target audience, and what you need.")
    console.print("   Be as specific as possible for better results.\n")
    
    user_input = Prompt.ask(
        "[cyan]Your request[/cyan]",
        default="I need a flyer for my new bakery in Mumbai"
    )
    
    return user_input

def format_result(result):
    """Format and display the crew execution result."""
    console.print("\n" + "="*80)
    console.print("🎯 [bold green]GotPrint AI Assistant Results[/bold green]")
    console.print("="*80)
    
    # Check if images were generated
    if "generated_images" in str(result) and "Image generated successfully" in str(result):
        console.print("\n🖼️ [bold green]Images Generated Successfully![/bold green]")
        console.print("📁 Check the 'generated_images' folder for your AI-generated images.")
    
    # Split result into sections if it contains multiple agent outputs
    sections = str(result).split("Agent:")
    
    for i, section in enumerate(sections):
        if section.strip():
            if i == 0:
                # First section is usually the final output
                panel = Panel(
                    section.strip(),
                    title="📋 Complete Analysis & Recommendations",
                    border_style="green",
                    padding=(1, 2)
                )
                console.print(panel)
            else:
                # Individual agent outputs
                lines = section.strip().split('\n')
                agent_name = lines[0] if lines else f"Agent {i}"
                content = '\n'.join(lines[1:]) if len(lines) > 1 else "No content"
                
                panel = Panel(
                    content,
                    title=f"🤖 {agent_name}",
                    border_style="blue",
                    padding=(1, 2)
                )
                console.print(panel)

def save_result(result, filename="gotprint_result.txt"):
    """Save the result to a file."""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"GotPrint AI Assistant Results\n")
            f.write("="*50 + "\n\n")
            f.write(str(result))
            f.write(f"\n\nGenerated by GotPrint AI Assistant")
        
        console.print(f"\n💾 Results saved to: [cyan]{filename}[/cyan]")
        return True
    except Exception as e:
        console.print(f"❌ Error saving file: {str(e)}")
        return False

def main():
    """Main application entry point."""
    try:
        # Display welcome and configuration
        display_welcome()
        display_model_info()
        
        # Check if API keys are configured
        model_info = llm_config.get_model_info()
        if not model_info["openai_available"] and not model_info["gemini_available"]:
            console.print("\n❌ [bold red]Error: No LLM provider configured![/bold red]")
            console.print("Please set either OPENAI_API_KEY or GEMINI_API_KEY in your .env file")
            return
        
        # Show examples and get user input
        display_examples()
        user_input = get_user_input()
        
        if not user_input.strip():
            console.print("❌ No input provided. Exiting...")
            return
        
        # Initialize and run the crew
        console.print("\n🚀 [bold yellow]Initializing GotPrint AI Assistant...[/bold yellow]")
        
        with console.status("[bold green]Processing your request..."):
            gotprint_crew = GotPrintCrew()
            
            # Prepare inputs
            inputs = {
                "user_input": user_input
            }
            
            # Execute the crew
            result = gotprint_crew.kickoff(inputs=inputs)
        
        # Display and save results
        format_result(result)
        
        # Ask if user wants to save results
        save_option = Prompt.ask(
            "\n💾 Save results to file?", 
            choices=["y", "n"], 
            default="y"
        )
        
        if save_option.lower() == "y":
            filename = Prompt.ask(
                "📁 Filename", 
                default=f"gotprint_result_{user_input[:20].replace(' ', '_')}.txt"
            )
            save_result(result, filename)
        
        console.print("\n✨ [bold green]Thank you for using GotPrint AI Assistant![/bold green]")
        
    except KeyboardInterrupt:
        console.print("\n\n👋 Goodbye!")
    except Exception as e:
        console.print(f"\n❌ [bold red]An error occurred: {str(e)}[/bold red]")
        console.print("Please check your configuration and try again.")

if __name__ == "__main__":
    main()