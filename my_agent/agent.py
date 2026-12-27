
from pathlib import Path
from dotenv import load_dotenv

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from .github_tools import get_github_issue

# Load .env from this folder
load_dotenv(Path(__file__).with_name(".env"))

root_agent = Agent(
    name="issue_analyzer",
    model=LiteLlm(model="groq/openai/gpt-oss-20b"),

    description=(
        "An AI agent that fetches and analyzes GitHub issues."
    ),

    instruction="""
    You are an Issue Analyzer Agent for AutoPR AI.

    Your responsibilities:

    1. Ask the user for repository owner,
       repository name and issue number if missing.

    2. Use get_github_issue tool to fetch
       the actual GitHub issue.

    3. Analyze the issue carefully.

    4. Identify:
       - What is the actual problem?
       - What is the expected behavior?
       - What might be causing the issue?
       - Which files or modules may be affected?
       - What is the suggested solution?

    5. Return a clear and structured analysis.

    Important:
    - Never invent issue details.
    - Base your analysis on fetched issue data.
    - If GitHub returns an error, explain it.
    - Do not modify any repository files.
    - Do not create commits or pull requests.
    """,

    tools=[get_github_issue]
)
