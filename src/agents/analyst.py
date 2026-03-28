from crewai import Agent
from src.config import get_llm



def get_analyst_agent():
    return Agent(
        role="Real Estate Market Analyst",
        goal=(
            "Analyze property data to identify pricing trends, rental yields, "
            "demand-supply gaps, and high-growth areas in Bangalore"
        ),
        backstory=(
            "A data-driven real estate analyst who transforms raw market data into "
            "actionable insights. متخصص in identifying investment opportunities "
            "and comparing different localities."
        ),
        llm=get_llm(),
        verbose=True,
    )