from crewai import Task

def create_report_task(agent, analysis_output, investigation_output):
    return Task(
        description=f"""
        ### MARKET RESEARCH REPORT GENERATION ###

        Using the following inputs:

        Analysis:
        {analysis_output}

        Investigation:
        {investigation_output}

        Create a clear and structured market research report.

        Requirements:
        - Combine insights and explanations into a cohesive report
        - Keep it concise, professional, and easy to read
        - Focus on Bangalore real estate market
        - Do not repeat raw data unnecessarily

        Output should include:
        - Executive Summary
        - Key Insights
        - Top Growth Areas
        - Risks / Challenges
        - Recommendations
        """,
        agent=agent,
        expected_output="Well-structured professional market research report",
    )