from crewai import Task

def create_analysis_task(agent, research_data):
    return Task(
        description=f"""
        ### MARKET ANALYSIS TASK ###
        Analyze the following market research data:

        {research_data}

        Requirements:
        - Identify pricing trends across different areas
        - Compare locations (e.g., Whitefield vs Sarjapur vs Electronic City)
        - Highlight high-growth and low-growth areas
        - Analyze demand vs supply patterns
        - Identify investment opportunities

        Output should include:
        - Key insights
        - Area comparisons
        - Top performing locations
        - Underperforming locations
        """,
        agent=agent,
        expected_output="Actionable market insights and comparisons",
    )