# Django Ninja + Ollama Chat App

## Overview

A streaming chat interface backed by a local Ollama instance (gemma4:e4b), exposed publicly via ngrok with basic auth protection.

## Architecture

Single Django project, no database, no migrations. Django Ninja provides the API, a single HTML template provides the frontend. Conversation history lives client-side.

## Components

### Backend — Django Ninja API

- **`POST /api/chat`** — accepts `{ messages: [{ role, content }] }`, streams response from Ollama
- Uses `StreamingHttpResponse` with SSE-style chunks
- Connects to Ollama at `http://localhost:11434/api/chat` using `httpx` with streaming
- Model: `gemma4:e4b`

### Frontend — Single HTML Template

- Served by Django at `/`
- Vanilla HTML/CSS/JS, dark theme, chat bubble layout
- Uses `fetch()` with `ReadableStream` reader for streaming token display
- Conversation history maintained in JS array, sent with each request

### Auth & Hosting

- No application-level auth
- ngrok basic auth: `ngrok http 8000 --basic-auth="user:pass"` — blocks unauthenticated requests at the tunnel
- Django dev server on port 8000

## Tech Stack

- Python (Poetry)
- Django + Django Ninja
- httpx (async streaming to Ollama)
- Vanilla JS frontend
- ngrok for public hosting

## What's Explicitly Out of Scope

- Database / models / migrations
- User accounts or sessions
- Message persistence
- Production deployment (this is a dev/demo tool)
