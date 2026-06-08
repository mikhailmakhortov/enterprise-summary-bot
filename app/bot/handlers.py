from telebot import TeleBot

from app.services.message_service import save_message
from app.services.summary_service import build_summary


def register_handlers(bot: TeleBot) -> None:
    @bot.message_handler(commands=["summary"])
    def manual_summary(message):
        summary = build_summary(str(message.chat.id))
        bot.send_message(message.chat.id, summary)

    @bot.message_handler(content_types=["text"])
    def handle_message(message):
        save_message(
            chat_id=str(message.chat.id),
            user=message.from_user.username or message.from_user.first_name or "unknown",
            text=message.text,
        )

