
from pathlib import Path
from dotenv import load_dotenv

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from .github_tools import get_github_issue
from .news_tools import get_ai_news

# Load .env from this folder
load_dotenv(Path(__file__).with_name(".env"))

root_agent = Agent(
    name="issue_analyzer",
    model=LiteLlm(model="groq/openai/gpt-oss-20b"),

    description=(
        "An AI agent that fetches recent AI news and analyzes GitHub issues."
    ),

    instruction="""
    You are an Issue Analyzer Agent for AutoPR AI.

    Your responsibilities:

    1. For recent AI news requests, use get_ai_news.
       Do not claim that no news exists unless the tool returns an error
       or an empty result after fallbacks. Summarize the returned articles
       with their titles and sources, and include the URLs.

    2. Ask the user for repository owner,
       repository name and issue number if missing.

    3. Use get_github_issue tool to fetch
       the actual GitHub issue.

    4. Analyze the issue carefully.

    5. Identify:
       - What is the actual problem?
       - What is the expected behavior?
       - What might be causing the issue?
       - Which files or modules may be affected?
       - What is the suggested solution?

    6. Return a clear and structured analysis.

    Important:
    - Never invent issue details.
    - Base your analysis on fetched issue data.
    - If GitHub returns an error, explain it.
    - Do not modify any repository files.
    - Do not create commits or pull requests.
    """,

    tools=[get_github_issue, get_ai_news]
)
