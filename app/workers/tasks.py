from app.services.summary_service import build_summary
from app.workers.celery_app import celery


@celery.task
def generate_summary_task(chat_id: str) -> str:
    return build_summary(chat_id)

