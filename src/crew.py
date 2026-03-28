from crewai import Crew

from agents.researcher import get_research_agent
from agents.analyst import get_analyst_agent
from agents.investigator import get_trend_investigator_agent
from agents.reporter import get_report_agent

from tasks.researcher_task import researcher_task
from tasks.analyst_task import analyst_task
from tasks.investigator_task import investigator_task   
from tasks.reporter_task  import reporter_task

from src.agents.github_agent import get_github_agent
from src.tasks.github_task import create_github_task


def build_crew(feature_request: str):
    research = get_research_agent()
    analyst = get_analyst_agent()
    investigate = get_trend_investigator_agent
    reporter = get_report_agent()


    coding_task = create_coding_task(backend, feature_request)

    # review_task = create_review_task(reviewer, "{coding_task_output}")
    # testing_task = create_testing_task(tester, "{review_task_output}")

    github_agent = get_github_agent()

    github_task = create_github_task(
        github_agent,
    )

    return Crew(
        agents=[backend, github_agent],
        tasks=[coding_task, github_task],
        verbose=True,
        memory=False,
    )