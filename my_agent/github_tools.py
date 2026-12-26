
import os
from github import Github, Auth
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def get_github_issue(
    owner: str,
    repo_name: str,
    issue_number: int
) -> dict:
    """
    Fetch a GitHub issue using repository owner,
    repository name and issue number.

    Args:
        owner: GitHub repository owner username.
        repo_name: GitHub repository name.
        issue_number: Issue number to fetch.

    Returns:
        Issue title, description, labels and comments.
    """

    token = os.getenv("GITHUB_TOKEN")

    if not token:
        return {
            "status": "error",
            "message": "GitHub token is missing."
        }

    try:
        auth = Auth.Token(token)
        github = Github(auth=auth)

        repo = github.get_repo(f"{owner}/{repo_name}")
        issue = repo.get_issue(number=issue_number)

        # Pull Requests are also represented as issues
        if issue.pull_request is not None:
            return {
                "status": "error",
                "message": "This number belongs to a Pull Request, not an issue."
            }

        comments = []

        for comment in issue.get_comments():
            comments.append({
                "author": comment.user.login,
                "body": comment.body
            })

        return {
            "status": "success",
            "repository": f"{owner}/{repo_name}",
            "issue_number": issue.number,
            "title": issue.title,
            "description": issue.body or "No description provided.",
            "state": issue.state,
            "labels": [label.name for label in issue.labels],
            "comments": comments
        }

    except Exception as error:
        return {
            "status": "error",
            "message": str(error)
        }
