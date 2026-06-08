from app.db.models import Message
from app.db.session import SessionLocal
from app.utils.text_cleaner import clean_text


def save_message(chat_id: str, user: str, text: str) -> None:
    cleaned_text = clean_text(text)
    if not cleaned_text:
        return

    db = SessionLocal()
    try:
        db.add(Message(chat_id=chat_id, user=user, text=cleaned_text))
        db.commit()
    finally:
        db.close()

