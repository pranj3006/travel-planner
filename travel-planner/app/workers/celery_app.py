from celery import Celery

from app.scheduler.jobs import run_daily_jobs

celery_app = Celery("travel-planner-system")
celery_app.conf.broker_url = "redis://localhost:6379/0"
celery_app.conf.result_backend = "redis://localhost:6379/0"



