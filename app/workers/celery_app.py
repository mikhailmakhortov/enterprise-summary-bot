from celery import Celery

from app.core.config import Config

celery = Celery("summary_bot", broker=Config.REDIS_URL, backend=Config.REDIS_URL)

