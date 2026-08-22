https://researchh.streamlit.app/

<img width="1787" height="1025" alt="Screenshot 2026-08-23 004908" src="https://github.com/user-attachments/assets/6b74095d-e9a0-495a-b723-e3e634ba00b3" />


# Multi-Agent Research System

A multi-agent research application built with Python, LangChain, LangGraph/LCEL, Mistral AI, Tavily Search, Beautiful Soup, and Streamlit.

## Features

- Search Agent: Finds recent and reliable web information with Tavily.
- Reader Agent: Selects relevant URLs and scrapes deeper content using Beautiful Soup.
- Writer Chain: Creates a structured research report.
- Critic Chain: Reviews the final report and gives feedback.
- Streamlit UI: Provides a visual interface to run and download research reports.

## Tech Stack

- Python
- Mistral AI
- LangChain
- LangGraph and LCEL
- Tavily
- Beautiful Soup
- Streamlit
- uv

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/akshayy143/Multi-Agent-AI-Research-system.git
cd Multi-Agent-AI-Research-system
```

### 2. Install dependencies

Using uv:

```bash
uv sync
```

Or, if you are using `requirements.txt`:

```bash
uv pip install -r requirements.txt
```

### 3. Configure API keys

Copy `.env.example` to `.env`:

```bash
copy .env.example .env
```

Then add your own keys:

```env
MISTRAL_API_KEY=your_mistral_api_key
TAVILY_API_KEY=your_tavily_api_key
```

### 4. Run the Streamlit app

```bash
uv run streamlit run ui.py
```

## Project Structure

```text
multi-agent-research-system/
│
├── agents.py
├── tools.py
├── pipeline.py
├── app.py
├── requirements.txt
├── .env.example
└── README.md
```

## Security

Never commit `.env`, API keys, passwords, or tokens to GitHub.
