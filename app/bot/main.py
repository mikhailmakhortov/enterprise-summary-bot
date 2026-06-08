from telebot import TeleBot

from app.bot.handlers import register_handlers
from app.bot.scheduler import start_scheduler
from app.core.config import Config
from app.core.logger import get_logger
from app.db.init_db import init_db

logger = get_logger(__name__)


def create_bot() -> TeleBot:
    if not Config.BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN is not configured")

    bot = TeleBot(Config.BOT_TOKEN)
    register_handlers(bot)
    return bot


def main() -> None:
    init_db()
    bot = create_bot()
    start_scheduler(bot)
    logger.info("Telegram bot started")
    bot.infinity_polling(skip_pending=True)


if __name__ == "__main__":
    main()

