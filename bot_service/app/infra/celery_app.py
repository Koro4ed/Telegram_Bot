from celery import Celery
from app.core.config import settings

celery_app = Celery(
    "tasks",
    broker=settings.RABBITMQ_URL,
    backend=settings.REDIS_URL,
)

import app.tasks.llm_tasks

celery_app.autodiscover_tasks(["app.tasks"])
