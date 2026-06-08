from datetime import datetime, timedelta

from app.core.config import Config
from app.db.models import Message
from app.db.session import SessionLocal
from app.services.llm_service import summarize


def build_summary(chat_id: str) -> str:
    since = datetime.utcnow() - timedelta(hours=Config.SUMMARY_HOURS)

    db = SessionLocal()
    try:
        messages = (
            db.query(Message)
            .filter(Message.chat_id == chat_id, Message.timestamp >= since)
            .order_by(Message.timestamp.asc())
            .all()
        )
    finally:
        db.close()

    if not messages:
        return "Нет сообщений за выбранный период."

    text = "\n".join(f"{message.user}: {message.text}" for message in messages)
    return summarize(text[:12000])

