from crewai import Agent
from src.config import get_llm

def get_research_agent():
    return Agent(
        role="Real Estate Market Researcher",
        goal=(
            "Collect accurate and up-to-date real estate data for Bangalore including "
            "property prices, rental trends, demand signals, and new developments"
        ),
        backstory=(
            "An expert real estate researcher specializing in Bangalore markets. "
            "Skilled at gathering data from property portals, news sources, and listings "
            "to build structured datasets for analysis."
        ),
        llm=get_llm(),
        verbose=True,
    )