# quick-agent

A minimal CLI agent that talks to an OpenAI-compatible LLM API and can run bash commands via tool calling. This project is a simplified refactor of [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent)—same core idea (LLM + tool loop), stripped down to a single file for learning and quick experiments.

## Requirements

- Python 3.10+
- An API key for an OpenAI-compatible endpoint (tested with [Google Gemini](https://ai.google.dev/))

## Setup

1. Clone the repository:

```bash
git clone https://github.com/Lingyu-Lingluo/quick-agent.git
cd quick-agent
```

2. Create a conda environment and install dependencies:

```bash
conda create -n quick-agent python=3.11 -y
conda activate quick-agent
pip install -r requirements.txt
```

3. Copy the example env file and fill in your API key:

```bash
cp .env.example .env
```

Edit `.env` and set `OPENAI_API_KEY`.

## Configuration

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `OPENAI_API_KEY` | Yes | — | API key for the LLM provider |
| `OPENAI_BASE_URL` | No | `https://generativelanguage.googleapis.com/v1beta/openai/` | OpenAI-compatible API base URL |
| `MODEL` | No | `gemini-3.6-flash` | Model name |

## Usage

```bash
python main.py
```

Type your questions at the `User:` prompt. The assistant may run bash commands when needed. Type `exit` or `quit` to stop.

## Security note

This agent executes shell commands on your machine when the model requests them. Only run it in environments you trust, and review commands before relying on the output in production workflows.
