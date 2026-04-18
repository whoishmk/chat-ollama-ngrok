# Perceptro Chat

A real-time streaming AI chat interface powered by any Ollama model, built with Django Ninja and exposed publicly through ngrok.

The model is configurable via environment variable — just set `OLLAMA_MODEL` to use any model Ollama supports.

![Python](https://img.shields.io/badge/Python-3.12+-blue?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.0-green?logo=django&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-any_model-orange)

---

## Features

- **Streaming responses** — tokens appear in real-time as the model generates them
- **Markdown rendering** — headings, code blocks with syntax highlighting, tables, lists, and more
- **LaTeX math** — inline and display math via KaTeX
- **Thinking blocks** — collapsible view of the model's reasoning process (toggleable)
- **Stop generation** — cancel a response mid-stream
- **Basic auth** — password-protected via environment variables to prevent unauthorized access
- **ngrok tunnel** — one command to share publicly with a secure URL
- **No database** — zero setup, conversation history lives in the browser

## Prerequisites

- [Python 3.12+](https://www.python.org/downloads/)
- [Poetry](https://python-poetry.org/docs/#installation)
- [Ollama](https://ollama.com/) running locally
- [ngrok](https://ngrok.com/) (free account, authtoken configured)

### Quick Ollama setup

```bash
ollama pull <model-name>
ollama serve
```

### ngrok authtoken

```bash
ngrok config add-authtoken YOUR_TOKEN
```

## Installation

```bash
git clone https://github.com/whoishmk/chat-ollama-ngrok.git
cd chat-ollama-ngrok
poetry install
```

## Configuration

Copy `.env.example` to `.env` and edit:

```bash
cp .env.example .env
```

```
# Ollama
OLLAMA_URL=http://localhost:11434/api/chat
OLLAMA_MODEL=gemma4:e4b

# Basic Auth
PERCEPTRO_USER=your_username
PERCEPTRO_PASS=your_password
```

## Running

### Using Make (recommended)

```bash
# Start both Django server and ngrok tunnel
make run

# Or run them separately
make server    # Django on port 8000
make tunnel    # ngrok tunnel to port 8000

# Install dependencies
make install

# Stop all running processes
make stop
```

### Manual

**Terminal 1 — Django server:**

```bash
poetry run python manage.py runserver 8000
```

**Terminal 2 — ngrok tunnel:**

```bash
ngrok http 8000
```

Then open `http://localhost:8000` (local) or the ngrok URL (public).

## Project Structure

```
chat-ollama-ngrok/
  manage.py              # Django entry point
  pyproject.toml         # Poetry dependencies
  .env.example           # Example config (copy to .env)
  chat_project/
    settings.py          # Django config (no database)
    urls.py              # Routes: / (frontend), /api/ (ninja)
  chat/
    api.py               # POST /api/chat — streams from Ollama
    middleware.py         # Basic auth middleware
    views.py             # Serves the frontend
  templates/
    index.html           # Chat UI with markdown, math, thinking blocks
```

## Tech Stack

| Layer     | Tech                                 |
|-----------|--------------------------------------|
| Backend   | Django 6, Django Ninja               |
| AI Model  | Any Ollama model                     |
| HTTP      | httpx (streaming)                    |
| Frontend  | Vanilla JS, marked.js, hljs, KaTeX  |
| Tunnel    | ngrok                                |
| Auth      | HTTP Basic Auth (middleware)         |

## License

MIT
