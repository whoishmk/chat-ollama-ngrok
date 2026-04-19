import os
import threading
import time

import httpx

OLLAMA_BASE = os.environ.get("OLLAMA_URL", "http://localhost:11434/api/chat").rsplit("/api", 1)[0]
MODEL = os.environ.get("OLLAMA_MODEL", "gemma4:e4b")
IDLE_TIMEOUT = int(os.environ.get("OLLAMA_IDLE_TIMEOUT", 300))

_last_activity = 0.0
_lock = threading.Lock()
_watcher_started = False


def _is_model_loaded():
    try:
        r = httpx.get(f"{OLLAMA_BASE}/api/ps", timeout=3)
        if r.status_code == 200:
            models = r.json().get("models", [])
            return any(m.get("name", "").startswith(MODEL) for m in models)
    except Exception:
        pass
    return False


def _unload_model():
    print(f"[ollama-manager] Unloading {MODEL} (idle timeout)...")
    try:
        httpx.post(
            f"{OLLAMA_BASE}/api/generate",
            json={"model": MODEL, "keep_alive": 0},
            timeout=10,
        )
        print(f"[ollama-manager] {MODEL} unloaded — RAM freed.")
    except Exception as e:
        print(f"[ollama-manager] Failed to unload: {e}")


def _idle_watcher():
    global _last_activity
    while True:
        time.sleep(5)
        if _last_activity == 0:
            continue
        elapsed = time.time() - _last_activity
        if elapsed > IDLE_TIMEOUT and _is_model_loaded():
            _unload_model()
            _last_activity = 0


def touch():
    """Call on every chat request to mark activity and start the watcher."""
    global _last_activity, _watcher_started

    _last_activity = time.time()

    with _lock:
        if not _watcher_started:
            _watcher_started = True
            t = threading.Thread(target=_idle_watcher, daemon=True)
            t.start()
            print(f"[ollama-manager] Idle watcher started (timeout: {IDLE_TIMEOUT}s)")
