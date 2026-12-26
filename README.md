# AUTO-PR-GITHUB-AI

An experimental Python project for analyzing GitHub issues and generating AI-powered pull request assistance.

## Features

- Google ADK `issue_analyzer` agent for understanding GitHub issues
- Gemini model integration
- LangChain example using the Gemini OpenAI-compatible API

## Project Structure

```text
.
|-- my_agent/
|   |-- __init__.py
|   `-- agent.py
|-- kj.py
|-- requirements.txt
`-- README.md
```

## Requirements

- Python 3.10 or later
- A Google Gemini API key
- Git

## Setup

Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```dotenv
GEMINI_API_KEY=your_gemini_api_key
```

Do not commit the `.env` file. It is already ignored by Git.

## Run the LangChain Demo

```powershell
python kj.py
```

## Run the Issue Analyzer Agent

```powershell
python -m google.adk.cli web
```

Select `issue_analyzer` from the ADK interface, then enter details from a GitHub issue.

## Issue Analyzer Behavior

The agent:

1. Understands the reported GitHub issue
2. Identifies the root problem
3. Explains the expected solution

It is currently configured to analyze issues without modifying repository code.
run it python -m google.adk.cli web