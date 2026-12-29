
from pathlib import Path

MAX_FILE_SIZE = 100_000

def read_repository_file(repo_path: str, file_path: str) -> dict:
    """
    Read the content of a specific file inside a repository.
    """

    try:
        root = Path(repo_path).resolve()
        target = (root / file_path).resolve()

        # Prevent reading files outside repository
        if not target.is_relative_to(root):
            return {
                "status": "error",
                "message": "Access outside repository is not allowed."
            }

        if not target.exists() or not target.is_file():
            return {
                "status": "error",
                "message": "File not found."
            }

        if target.stat().st_size > MAX_FILE_SIZE:
            return {
                "status": "error",
                "message": "File is too large to read."
            }

        content = target.read_text(encoding="utf-8")

        return {
            "status": "success",
            "file_path": str(target.relative_to(root)),
            "content": content
        }

    except UnicodeDecodeError:
        return {
            "status": "error",
            "message": "File is not a readable UTF-8 text file."
        }

    except Exception as error:
        return {
            "status": "error",
            "message": str(error)
        }
