from django.urls import path
from .views import dashboard

app_name = "benchmark"
urlpatterns = [
    path("", dashboard, name="dashboard"),
]
