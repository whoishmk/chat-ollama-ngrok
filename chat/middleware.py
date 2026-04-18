import base64
import os

from django.http import HttpResponse

USERNAME = os.environ.get("PERCEPTRO_USER", "hasib")
PASSWORD = os.environ.get("PERCEPTRO_PASS", "perceptro123")


class BasicAuthMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        auth = request.META.get("HTTP_AUTHORIZATION", "")
        if not auth.startswith("Basic "):
            return self._deny()
        try:
            decoded = base64.b64decode(auth[6:]).decode("utf-8")
            user, pwd = decoded.split(":", 1)
            if user == USERNAME and pwd == PASSWORD:
                return self.get_response(request)
        except Exception:
            pass
        return self._deny()

    def _deny(self):
        resp = HttpResponse("Unauthorized", status=401)
        resp["WWW-Authenticate"] = 'Basic realm="Perceptro Chat"'
        return resp
