from crewai.tools import BaseTool
from github import Github
import os
import uuid


class MarketResearchTool(BaseTool):

    name: str = "save_market_research_report"
    description: str = ("Save market research report to local storage")


    def _run(self, report_content: str) -> str:
        token = os.getenv("GITHUB_TOKEN")
        repo_name = os.getenv("GITHUB_REPO")

        g = Github(token)
        repo = g.get_repo(repo_name)

        branch_name = f"ai-update-{uuid.uuid4().hex[:6]}"

        base = repo.get_branch("main")
        repo.create_git_ref(ref=f"refs/heads/{branch_name}", sha=base.commit.sha)

        folder = Path("reports")
        folder.mkdir(exist_ok=True)

        file_name = f"market_report_{uuid.uuid4().hex[:6]}.txt"
        file_path = folder / file_name

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(report_content)

        return f"Report saved at: {file_path}"
    
    
