from django.urls import path
from chat.api import api
from chat.views import index

urlpatterns = [
    path("", index),
    path("api/", api.urls),
]
