from crewai import Task

def create_investigation_task(agent, analysis_output):
    return Task(
        description=f"""
        ### MARKET TREND INVESTIGATION TASK ###
        Based on the following market analysis:

        {analysis_output}

        Investigate the underlying reasons behind the observed trends.

        Requirements:
        - Explain WHY certain areas are growing or declining
        - Identify external factors influencing trends:
            - Infrastructure (metro, roads, airport expansion)
            - IT hubs and employment zones
            - Government policies
            - Migration and population growth
        - Connect causes with observed price/demand changes

        Output should include:
        - Key drivers for each major trend
        - Area-wise reasoning
        - External influencing factors
        """,
        agent=agent,
        expected_output="Explanations of trends with supporting reasoning",
    )