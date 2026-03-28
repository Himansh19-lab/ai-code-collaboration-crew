from crewai import Agent
from src.config import get_llm



def get_github_agent():
    return Agent(
        role="Market Research Analyst",
        goal="Analyze market data to generate insights on trends, competitors, and opportunities",
        backstory=(
            "Expert in market research and data analysis with experience in identifying "
            "industry trends, evaluating competitors, and delivering actionable insights "
            "for business and investment decisions."
        ),
        llm=get_llm(),
        verbose=True,
    )
