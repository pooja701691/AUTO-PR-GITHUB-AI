
import os
from pathlib import Path
from git import Repo

WORKSPACE = Path("workspaces").resolve()

def clone_github_repo(owner: str, repo_name: str) -> dict:
    """
    Clone a GitHub repository into local workspace.

    Args:
        owner: GitHub username.
        repo_name: Repository name.
    """

    try:
        WORKSPACE.mkdir(parents=True, exist_ok=True)

        repo_path = WORKSPACE / repo_name

        # Prevent unsafe repository names and paths
        if not owner or not repo_name:
            return {"status": "error", "message": "Owner and repo are required."}

        if repo_path.parent != WORKSPACE or repo_path.exists():
            return {
                "status": "error",
                "message": "Invalid repository name or workspace already exists."
            }

        token = os.getenv("GITHUB_TOKEN")

        if not token:
            return {
                "status": "error",
                "message": "GitHub token missing."
            }

        # Authenticate without embedding token in clone URL
        url = f"https://github.com/{owner}/{repo_name}.git"

        Repo.clone_from(
            url,
            str(repo_path),
            depth=1,
            env={
                **os.environ,
                "GIT_TERMINAL_PROMPT": "0",
                "GIT_CONFIG_COUNT": "1",
                "GIT_CONFIG_KEY_0": "http.https://github.com/.extraheader",
                "GIT_CONFIG_VALUE_0": f"AUTHORIZATION: basic {__import__('base64').b64encode(('x-access-token:' + token).encode()).decode()}"
            }
        )

        return {
            "status": "success",
            "repository": f"{owner}/{repo_name}",
            "local_path": str(repo_path),
            "message": "Repository cloned successfully."
        }

    except Exception as error:
        return {
            "status": "error",
            "message": str(error)
        }

from pathlib import Path

def explore_repository(repo_path: str) -> dict:
    """
    Explore the cloned repository and collect its file structure.
    """

    try:
        path = Path(repo_path).resolve()

        if not path.exists() or not path.is_dir():
            return {
                "status": "error",
                "message": "Repository path does not exist."
            }

        files = []

        ignored_dirs = {
            ".git",
            "node_modules",
            "__pycache__",
            ".venv",
            "venv",
            "dist",
            "build"
        }

        for file in path.rglob("*"):

            if any(part in ignored_dirs for part in file.parts):
                continue

            if file.is_file():
                files.append({
                    "file_name": file.name,
                    "file_path": str(file.relative_to(path))
                })

        return {
            "status": "success",
            "repository_path": str(path),
            "total_files": len(files),
            "files": files
        }

    except Exception as error:
        return {
            "status": "error",
            "message": str(error)
        }
result = explore_repository("workspaces/react")

print(result)