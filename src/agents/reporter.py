from crewai import Agent
from src.config import get_llm

def get_report_agent():
    return Agent(
        role="Real Estate Report Generator",
        goal=(
            "Create clear, structured, and professional market research reports "
            "with insights, trends, opportunities, and recommendations"
        ),
        backstory=(
            "A professional report writer who converts complex analysis into "
            "easy-to-understand insights for investors and decision-makers."
        ),
        llm=get_llm(),
        verbose=True,
    )
