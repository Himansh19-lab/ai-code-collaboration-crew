from crewai import Task


def create_research_task(agent, research_query):
    return Task(
        description=f"""
        ### MARKET RESEARCH TASK ###
        Conduct detailed market research based on the following query:

        {research_query}

        Requirements:
        - Focus on Bangalore real estate market
        - Collect relevant and recent data
        - Include property prices, rental trends, and demand indicators
        - Identify key locations (e.g., Whitefield, Sarjapur, Electronic City)
        - Use structured format (bullet points or sections)
        - Avoid assumptions; base insights on realistic patterns

        Output should include:
        - Key data points
        - Area-wise observations
        - Notable trends
        """,
        agent=agent,
        expected_output="Structured market research data and observations",
    )