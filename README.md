# LLM Benchmarking Framework — Django Sprint 1

This is the first Django milestone for the dissertation project:
**A Reproducible Multi-Domain Benchmarking Framework for Comparative Evaluation of Large Language Models Across Real-World Tasks.**

## Included
- Django project and benchmark app
- SQLite local development with PostgreSQL-ready settings
- Database models for tasks, experiments, responses and evaluations
- Django admin configuration
- Benchmark CSV/Excel import command
- Initial research dashboard
- Benchmark dataset folder

## Local setup

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py import_benchmark data/benchmark_dataset_v1.xlsx --version v1.0
python manage.py runserver
```

Open:
- Dashboard: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

## Sprint 2
The next milestone will add provider adapters for OpenAI, Gemini and Claude,
experiment execution, response logging and reproducibility metadata.
