<div align="center">

# JSON Data Automation Agent

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-3_Flash_Preview-4285F4)
![LangChain](https://img.shields.io/badge/LangChain-Agent_Workflow-1C3C3C)
![MCP](https://img.shields.io/badge/MCP-Tool_Integration-0A7EA4)

</div>

AI-powered CLI project for JSON automation, structured sample data generation, and email workflows through LangChain, Gemini, and MCP-based tools.

## Project Overview

This project is designed as a practical agent playground. It mixes LLM-driven reasoning with local tools so the assistant can generate sample user data, read and write JSON files, and even trigger email-related actions through a connected MCP tool.

## What Makes It Useful

- Reads JSON files and returns formatted structured content.
- Writes dictionaries to JSON files with pretty formatting.
- Generates sample user datasets with configurable names, domains, and ages.
- Includes a mail-focused assistant powered by MCP.
- Uses environment variables for Gemini and email credentials instead of hardcoding secrets.

## Tech Stack

- Python
- LangChain
- Gemini `gemini-3.1-flash-preview`
- MCP server tooling
- `python-dotenv`

## Project Structure

```text
json agent/
├── json-agent.py
├── chat.py
├── email_sender.py
├── old.py
├── requirements.txt
└── .env.example
```

## Environment Variables

Create a `.env` file from `.env.example` and provide:

- `GEMINI_API_KEY`
- `SENDER`
- `APP_PASSWORD`

## Run The JSON Agent

```bash
python -m venv .venv
pip install -r requirements.txt
python json-agent.py
```

## Run The Mailer Agent

```bash
python chat.py
```

## Included Agent Roles

- `json-agent.py` focuses on JSON operations and synthetic data generation.
- `chat.py` acts like a general assistant with email-sending capability.
- `email_sender.py` exposes the email tool through MCP.
- `old.py` is a legacy runner kept as a reference implementation.

## Great Use Cases

- Learning tool-augmented AI workflows
- Practicing JSON automation
- Building agent prototypes with Gemini plus LangChain
- Demonstrating MCP-based tool usage

## Future Improvements

- Add schema validation for generated JSON
- Support CSV and Excel export
- Add conversation memory persistence
- Add richer CLI command shortcuts
