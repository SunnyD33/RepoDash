from fastapi import APIRouter

from backend.github_client import GitHubClient
from utils.curated_summary import CuratedSummary

router = APIRouter()
client = GitHubClient()


@router.get("/api/repo/{owner}/{repo}")
def get_repo_info(owner, repo):
    """
    Endpoint that provides a curated summary of the repo that is requested by the user
    """
    repo_info = client.get_repository(owner, repo)

    # Take information from the repo and extract needed data
    summary_tool = CuratedSummary()
    curated_data = summary_tool.createSummary(repo_info)

    return curated_data


@router.get("/api/repo/{owner}/{repo}/languages")
def get_repo_languages(owner, repo):
    """
    Endpoint to get the languages used for the repo
    """
    return client.get_languages(owner, repo)


@router.get("/api/repo/{owner}/{repo}/commits")
def get_repo_commit_activity(owner, repo):
    """
    Endpoint to get commit activity for the requested repo
    """
    return client.get_commit_activity(owner, repo)


@router.get("/api/repo/{owner}/{repo}/contributors")
def get_contributors(owner, repo):
    """
    Endpoint to get contributor details for the requested repo
    """
    return client.get_contributors(owner, repo)
