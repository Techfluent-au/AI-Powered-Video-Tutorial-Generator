import os
from celery import Celery
from dotenv import load_dotenv

load_dotenv()

celery_broker_url = os.environ.get("CELERY_BROKER_URL", "redis://localhost:6379/0")
celery_result_backend = os.environ.get("CELERY_RESULT_BACKEND", "redis://localhost:6379/0")

celery_app = Celery(
    "tasks",
    broker=celery_broker_url,
    backend=celery_result_backend,
    include=["tasks"]
)

celery_app.conf.update(
    task_track_started=True,
)
