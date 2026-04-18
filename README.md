# Perceptro Chat

A streaming AI chat interface powered by **Gemma4** (via Ollama), built with Django Ninja and exposed publicly through ngrok.

![Python](https://img.shields.io/badge/Python-3.12+-blue?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.0-green?logo=django&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-gemma4:e4b-orange)

---

## Features

- **Streaming responses** — tokens appear in real-time as the model generates them
- **Markdown rendering** — headings, code blocks with syntax highlighting, tables, lists, and more
- **Thinking blocks** — collapsible view of the model's reasoning process
- **Basic auth** — password-protected via environment variables to prevent unauthorized access
- **ngrok tunnel** — one command to share publicly with a secure URL
- **No database** — zero setup, conversation history lives in the browser

## Prerequisites

- [Python 3.12+](https://www.python.org/downloads/)
- [Poetry](https://python-poetry.org/docs/#installation)
- [Ollama](https://ollama.com/) running locally with the `gemma4:e4b` model
- [ngrok](https://ngrok.com/) (free account, authtoken configured)

### Quick Ollama setup

```bash
ollama pull gemma4:e4b
ollama serve
```

### ngrok authtoken

```bash
ngrok config add-authtoken YOUR_TOKEN
```

## Installation

```bash
git clone <repo-url>
cd perceptro-chat
poetry install
```

## Configuration

Copy and edit the `.env` file to set your auth credentials:

```
PERCEPTRO_USER=hasib
PERCEPTRO_PASS=perceptro123
```

These protect the app behind HTTP Basic Auth when exposed via ngrok.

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
perceptro-chat/
  manage.py              # Django entry point
  pyproject.toml         # Poetry dependencies
  .env                   # Auth credentials (not committed)
  chat_project/
    settings.py          # Django config (no database)
    urls.py              # Route: / (frontend), /api/ (ninja)
  chat/
    api.py               # POST /api/chat — streams from Ollama
    middleware.py         # Basic auth middleware
    views.py             # Serves the frontend
  templates/
    index.html           # Chat UI with markdown + thinking blocks
```

## Tech Stack

| Layer     | Tech                          |
|-----------|-------------------------------|
| Backend   | Django 6, Django Ninja        |
| AI Model  | Gemma4:e4b via Ollama         |
| HTTP      | httpx (streaming)             |
| Frontend  | Vanilla JS, marked.js, hljs  |
| Tunnel    | ngrok                         |
| Auth      | HTTP Basic Auth (middleware)  |

## License

MIT
