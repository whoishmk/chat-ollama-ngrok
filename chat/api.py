import json
import os
from typing import List

import httpx
from django.http import StreamingHttpResponse
from ninja import NinjaAPI, Schema

api = NinjaAPI()

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434/api/chat")
MODEL = os.environ.get("OLLAMA_MODEL", "gemma4:e4b")


class Message(Schema):
    role: str
    content: str


class ChatRequest(Schema):
    messages: List[Message]
    think: bool = True


def stream_ollama(messages: list[dict], think: bool = True):
    with httpx.Client(timeout=120) as client:
        with client.stream(
            "POST",
            OLLAMA_URL,
            json={"model": MODEL, "messages": messages, "stream": True, "think": think},
        ) as response:
            for line in response.iter_lines():
                if not line:
                    continue
                data = json.loads(line)
                msg = data.get("message", {})
                content = msg.get("content", "")
                thinking = msg.get("thinking", "")
                chunk = {}
                if thinking:
                    chunk["thinking"] = thinking
                if content:
                    chunk["content"] = content
                if chunk:
                    yield f"data: {json.dumps(chunk)}\n\n"
                if data.get("done"):
                    yield "data: [DONE]\n\n"
                    break


@api.post("/chat")
def chat(request, payload: ChatRequest):
    from chat.ollama_manager import touch
    touch()
    messages = [m.dict() for m in payload.messages]
    response = StreamingHttpResponse(
        stream_ollama(messages, think=payload.think),
        content_type="text/event-stream",
    )
    response["Cache-Control"] = "no-cache"
    response["X-Accel-Buffering"] = "no"
    return response
