from django.db import models

class BenchmarkTask(models.Model):
    task_id = models.CharField(max_length=30, unique=True)
    domain = models.CharField(max_length=100)
    subdomain = models.CharField(max_length=100)
    difficulty = models.CharField(max_length=20)
    prompt = models.TextField()
    reference_answer_or_rubric = models.TextField()
    evaluation_method = models.CharField(max_length=255)
    source_type = models.CharField(max_length=255, blank=True)
    dataset_version = models.CharField(max_length=30, default="v1.0")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["task_id"]

    def __str__(self):
        return f"{self.task_id} - {self.domain}"

class Experiment(models.Model):
    name = models.CharField(max_length=150)
    provider = models.CharField(max_length=50)
    model_name = models.CharField(max_length=120)
    dataset_version = models.CharField(max_length=30, default="v1.0")
    temperature = models.FloatField(default=0.0)
    max_tokens = models.PositiveIntegerField(default=1000)
    status = models.CharField(max_length=30, default="planned")
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.model_name})"

class ModelResponse(models.Model):
    experiment = models.ForeignKey(Experiment, on_delete=models.CASCADE, related_name="responses")
    task = models.ForeignKey(BenchmarkTask, on_delete=models.CASCADE, related_name="responses")
    raw_response = models.TextField(blank=True)
    latency_seconds = models.FloatField(null=True, blank=True)
    input_tokens = models.PositiveIntegerField(null=True, blank=True)
    output_tokens = models.PositiveIntegerField(null=True, blank=True)
    total_tokens = models.PositiveIntegerField(null=True, blank=True)
    estimated_cost_usd = models.DecimalField(max_digits=12, decimal_places=6, null=True, blank=True)
    error = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("experiment", "task")

    def __str__(self):
        return f"{self.experiment} - {self.task.task_id}"

class EvaluationResult(models.Model):
    response = models.OneToOneField(ModelResponse, on_delete=models.CASCADE, related_name="evaluation")
    accuracy_score = models.FloatField(null=True, blank=True)
    semantic_similarity = models.FloatField(null=True, blank=True)
    consistency_score = models.FloatField(null=True, blank=True)
    hallucination_flag = models.BooleanField(null=True, blank=True)
    notes = models.TextField(blank=True)
    evaluated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Evaluation: {self.response}"
