"""
GotPrint Multi-Agent AI Workflow - CrewAI Implementation

This is the main crew orchestration file using the CrewBase pattern.
It defines agents, tasks, and coordinates the multi-agent workflow.
"""

from typing import List
from crewai import Agent, Crew, Task, Process
from crewai.project import CrewBase, agent, crew, task
from llm_config import get_default_llm
from custom_tools import PrintDesignTool, ColorPaletteTool, PrintProductionTool, ImageGenerationTool


@CrewBase
class GotPrintCrew:
    """GotPrint AI Assistant Crew for print material design and content creation."""
    
    agents_config = 'agents.yaml'
    tasks_config = 'tasks.yaml'

    def __init__(self) -> None:
        """Initialize the crew with default LLM configuration."""
        self.llm = get_default_llm()
        self.print_design_tool = PrintDesignTool()
        self.color_palette_tool = ColorPaletteTool()
        self.print_production_tool = PrintProductionTool()
        self.image_generation_tool = ImageGenerationTool()

    @agent
    def content_strategist(self) -> Agent:
        """
        Content Strategy Expert agent that analyzes user requirements
        and develops comprehensive marketing strategy.
        """
        return Agent(
            config=self.agents_config['content_strategist'],
            llm=self.llm,
            tools=[self.print_design_tool],
            verbose=True,
            memory=True,
            max_iter=3,
            allow_delegation=True
        )

    @agent
    def copywriter(self) -> Agent:
        """
        Expert copywriter agent that creates compelling marketing copy
        including headlines, body text, and call-to-action phrases.
        """
        return Agent(
            config=self.agents_config['copywriter'],
            llm=self.llm,
            verbose=True,
            memory=True,
            max_iter=2,
            allow_delegation=False
        )

    @agent
    def design_consultant(self) -> Agent:
        """
        Senior design consultant agent that provides comprehensive
        design recommendations for print materials.
        """
        return Agent(
            config=self.agents_config['design_consultant'],
            llm=self.llm,
            tools=[
                self.color_palette_tool, 
                self.print_production_tool,
                self.print_design_tool
            ],
            verbose=True,
            memory=True,
            max_iter=2,
            allow_delegation=False
        )

    @agent
    def image_prompt_engineer(self) -> Agent:
        """
        AI image generation specialist that creates detailed prompts
        for generating professional visual assets.
        """
        return Agent(
            config=self.agents_config['image_prompt_engineer'],
            llm=self.llm,
            tools=[self.image_generation_tool],
            verbose=True,
            memory=True,
            max_iter=2,
            allow_delegation=False
        )

    @task
    def analyze_user_requirements(self) -> Task:
        """
        Task for analyzing user input and developing comprehensive
        content strategy and requirements analysis.
        """
        return Task(
            config=self.tasks_config['analyze_user_requirements'],
            agent=self.content_strategist()
        )

    @task
    def create_marketing_copy(self) -> Task:
        """
        Task for creating compelling marketing copy based on
        strategic analysis and requirements.
        """
        return Task(
            config=self.tasks_config['create_marketing_copy'],
            agent=self.copywriter(),
            context=[self.analyze_user_requirements()]
        )

    @task
    def develop_design_recommendations(self) -> Task:
        """
        Task for developing comprehensive design recommendations
        including layout, colors, typography, and specifications.
        """
        return Task(
            config=self.tasks_config['develop_design_recommendations'],
            agent=self.design_consultant(),
            context=[self.analyze_user_requirements(), self.create_marketing_copy()]
        )

    @task
    def create_image_generation_prompts(self) -> Task:
        """
        Task for creating detailed AI image generation prompts
        for visual assets production.
        """
        return Task(
            config=self.tasks_config['create_image_generation_prompts'],
            agent=self.image_prompt_engineer(),
            context=[
                self.analyze_user_requirements(), 
                self.create_marketing_copy(), 
                self.develop_design_recommendations()
            ]
        )

    @crew
    def crew(self) -> Crew:
        """
        Create the GotPrint AI Assistant crew with all agents and tasks.
        
        Returns:
            Configured Crew instance ready for execution
        """
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            memory=True,
            embedder={
                "provider": "openai",
                "config": {
                    "model": "text-embedding-3-small"
                }
            },
            planning=True,
            planning_llm=self.llm
        )

    def kickoff(self, inputs: dict) -> str:
        """
        Execute the crew with given inputs.
        
        Args:
            inputs: Dictionary containing user_input and other parameters
            
        Returns:
            Final crew execution result
        """
        try:
            print("🚀 Starting GotPrint AI Assistant Crew...")
            print(f"📝 Processing request: {inputs.get('user_input', 'No input provided')}")
            print("-" * 60)
            
            result = self.crew().kickoff(inputs=inputs)
            
            print("\n✅ Crew execution completed successfully!")
            print("=" * 60)
            
            return result
            
        except Exception as e:
            print(f"❌ Error during crew execution: {str(e)}")
            raise e