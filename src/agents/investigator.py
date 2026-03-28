from crewai import Agent
from src.config import get_llm

def get_trend_investigator_agent():
    return Agent(
        role="Real Estate Trend Investigator",
        goal=(
            "Explain the underlying reasons behind real estate trends such as "
            "price growth, demand spikes, and emerging hotspots"
        ),
        backstory=(
            "An investigative analyst who connects real estate trends with external factors "
            "like infrastructure projects, metro expansion, IT hubs, and government policies."
        ),
        llm=get_llm(),
        verbose=True,
    )