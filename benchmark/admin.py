from django.contrib import admin
from .models import BenchmarkTask, Experiment, ModelResponse, EvaluationResult

@admin.register(BenchmarkTask)
class BenchmarkTaskAdmin(admin.ModelAdmin):
    list_display = ("task_id", "domain", "subdomain", "difficulty", "dataset_version")
    list_filter = ("domain", "difficulty", "dataset_version")
    search_fields = ("task_id", "prompt", "subdomain")

@admin.register(Experiment)
class ExperimentAdmin(admin.ModelAdmin):
    list_display = ("name", "provider", "model_name", "dataset_version", "status", "created_at")
    list_filter = ("provider", "status", "dataset_version")
    search_fields = ("name", "model_name")

@admin.register(ModelResponse)
class ModelResponseAdmin(admin.ModelAdmin):
    list_display = ("experiment", "task", "latency_seconds", "total_tokens", "estimated_cost_usd", "created_at")
    list_filter = ("experiment__provider", "task__domain")
    search_fields = ("task__task_id", "raw_response")

@admin.register(EvaluationResult)
class EvaluationResultAdmin(admin.ModelAdmin):
    list_display = ("response", "accuracy_score", "semantic_similarity", "consistency_score", "hallucination_flag")
    list_filter = ("hallucination_flag",)
