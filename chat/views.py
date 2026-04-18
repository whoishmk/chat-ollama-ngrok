import os

from django.shortcuts import render


def index(request):
    return render(request, "index.html", {
        "model_name": os.environ.get("OLLAMA_MODEL", "gemma4:e4b"),
    })
