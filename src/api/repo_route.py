from fastapi import APIRouter

from backend.github_client import GitHubClient
from utils.curated_summary import CuratedSummary

router = APIRouter()


@router.get("/api/repo/{owner}/{repo}")
def get_repo_info(owner, repo):
    """
    Endpoint that provides a curated summary of the repo that is requested by the user
    """
    client = GitHubClient()
    repo_info = client.get_repository(owner, repo)

    # Take information from the repo and extract needed data
    summary_tool = CuratedSummary()
    curated_data = summary_tool.createSummary(repo_info)

    return curated_data
