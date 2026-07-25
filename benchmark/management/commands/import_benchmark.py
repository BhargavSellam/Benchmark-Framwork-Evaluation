from pathlib import Path
import pandas as pd
from django.core.management.base import BaseCommand, CommandError
from benchmark.models import BenchmarkTask

class Command(BaseCommand):
    help = "Import benchmark tasks from CSV or Excel."

    def add_arguments(self, parser):
        parser.add_argument("file_path")
        # parser.add_argument("--version", default="v1.0")
        parser.add_argument("--dataset-version",default="v1.0",help="Dataset version")

    def handle(self, *args, **options):
        path = Path(options["file_path"])
        if not path.exists():
            raise CommandError(f"File not found: {path}")

        if path.suffix.lower() == ".csv":
            df = pd.read_csv(path)
        elif path.suffix.lower() in {".xlsx", ".xls"}:
            df = pd.read_excel(path)
        else:
            raise CommandError("Only CSV and Excel files are supported.")

        created = updated = 0
        for _, row in df.iterrows():
            _, was_created = BenchmarkTask.objects.update_or_create(
                task_id=str(row["Task_ID"]),
                defaults={
                    "domain": str(row["Domain"]),
                    "subdomain": str(row["Subdomain"]),
                    "difficulty": str(row["Difficulty"]),
                    "prompt": str(row["Prompt"]),
                    "reference_answer_or_rubric": str(row["Reference_Answer_or_Rubric"]),
                    "evaluation_method": str(row["Evaluation_Method"]),
                    "source_type": str(row.get("Source_Type", "")),
                    "dataset_version": options["dataset_version"],
                },
            )
            created += int(was_created)
            updated += int(not was_created)

        self.stdout.write(self.style.SUCCESS(
            f"Import complete: {created} created, {updated} updated."
        ))
