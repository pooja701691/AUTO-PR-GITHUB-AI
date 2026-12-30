# AutoPR AI

AutoPR AI is an experimental AI-powered workflow for analyzing GitHub issues and preparing pull request assistance. The project uses Google ADK, Groq, and GitHub repository tools to inspect issue details and provide a structured implementation analysis.

## Features

- Fetch a GitHub issue by repository owner, repository name, and issue number
- Analyze issue title, description, labels, state, and comments
- Identify the problem, expected behavior, possible causes, affected areas, and suggested solution
- Retrieve recent AI news from Google News RSS
- Clone and explore repositories in an isolated local workspace
- Safely read repository files without allowing directory traversal
- Run the LangChain Groq demo separately

## Architecture

```mermaid
flowchart TD
    U[Developer] --> W[ADK Web Interface]
    W --> A[Issue Analyzer Agent]

    A -->|Analyze issue| G[GitHub Tools]
    G -->|Fetch issue and comments| GH[(GitHub API)]

    A -->|Fetch news| N[AI News Tool]
    N --> RSS[(Google News RSS)]

    A -->|Optional repository inspection| R[Repository Tools]
    R --> C[Clone Repository]
    C --> E[Explore Repository]
    E --> F[Read Repository Files]
    F --> X[Validated Workspace]

    A --> O[Structured Issue Analysis]
```

### Workflow Diagram

![AutoPR AI workflow diagram](assets/autopr-workflow.png)

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.10+ | Runtime |
| Google ADK | Agent orchestration and web interface |
| LiteLLM | Groq model integration |
| Groq `openai/gpt-oss-20b` | Issue analysis and response generation |
| PyGithub | GitHub issue access |
| GitPython | Repository cloning |
| Google News RSS | Recent AI news lookup |
| LangChain and LangGraph | Groq API demo and workflow support |
| python-dotenv | Environment variable management |

## Project Structure

```text
.
|-- my_agent/
|   |-- agent.py          # Issue analyzer root agent
|   |-- github_tools.py   # GitHub issue fetching
|   |-- news_tools.py     # Google News RSS lookup
|   |-- repo_tools.py     # Repository cloning and exploration
|   |-- read_repo.py      # Safe repository file reading
|   `-- .env              # Local agent environment variables
|-- kj.py                 # LangChain Groq demo
|-- requirements.txt
`-- README.md
```

## Prerequisites

- Python 3.10 or later
- Git
- A Groq API key
- A GitHub personal access token with permission to read repository issues

## Setup

### 1. Clone the repository

```powershell
git clone https://github.com/pooja701691/AUTO-PR-GITHUB-AI.git
cd AUTO-PR-GITHUB-AI
```

### 2. Create and activate a virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create `my_agent/.env`:

```dotenv
GROQ_API_KEY=your_groq_api_key
GITHUB_TOKEN=your_github_token
```

The agent loads this file from `my_agent/agent.py`. Keep it private and do not commit API keys or tokens.

## Run the Issue Analyzer

Run the ADK web interface from the project root:

```powershell
python -m google.adk.cli web
```

Open the local URL printed by ADK, select `issue_analyzer`, and provide:

1. Repository owner
2. Repository name
3. Issue number

Example prompt:

```text
Analyze issue 10 in pooja701691/AUTO-PR-GITHUB-AI
```

## Run the LangChain Demo

With `GROQ_API_KEY` configured, run:

```powershell
python kj.py
```

## Agent Behavior

The `issue_analyzer` agent:

1. Requests repository owner, repository name, and issue number when needed
2. Fetches the issue and comments through PyGithub
3. Analyzes the reported problem and identifies the expected behavior
4. Suggests possible causes and affected files or modules
5. Returns a clear, structured implementation analysis

The agent currently does not modify repository files, create commits, push branches, or open pull requests.

## Security

- API keys and GitHub tokens belong in ignored `.env` files
- Repository file reads are restricted to the selected repository root
- File reads are limited to 100 KB and require UTF-8 text
- Repository workspaces prevent unsafe repository names and repeated clone paths
- Git operations do not expose credentials in clone URLs

## Current Limitations

- Pull request creation is not implemented
- Automated code generation and editing are not implemented
- Automated test execution is not implemented
- Human approval and Git automation are planned workflow stages
