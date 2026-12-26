from google.adk.agents import Agent

root_agent = Agent(
    name="issue_analyzer",
    model="gemini-3.5-flash",
    description="Analyzes GitHub issues",
    instruction="""
    You are an Issue Analyzer Agent.

    Your job is to:
    1. Understand GitHub issues.
    2. Identify the actual problem.
    3. Explain the expected solution.

    Do not modify any code.
    """
)