from django.db.models import Avg, Count, Sum
from django.shortcuts import render
from .models import BenchmarkTask, Experiment, ModelResponse

def dashboard(request):
    context = {
        "task_count": BenchmarkTask.objects.count(),
        "experiment_count": Experiment.objects.count(),
        "response_count": ModelResponse.objects.count(),
        "average_latency": ModelResponse.objects.aggregate(v=Avg("latency_seconds"))["v"],
        "total_cost": ModelResponse.objects.aggregate(v=Sum("estimated_cost_usd"))["v"],
        "domain_breakdown": BenchmarkTask.objects.values("domain").annotate(total=Count("id")).order_by("domain"),
        "recent_experiments": Experiment.objects.order_by("-created_at")[:5],
    }
    return render(request, "benchmark/dashboard.html", context)
