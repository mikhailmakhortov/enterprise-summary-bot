from apscheduler.schedulers.background import BackgroundScheduler
from telebot import TeleBot

from app.core.config import Config
from app.core.logger import get_logger
from app.services.summary_service import build_summary

logger = get_logger(__name__)


def start_scheduler(bot: TeleBot) -> BackgroundScheduler:
    scheduler = BackgroundScheduler(timezone=Config.TIMEZONE)

    if Config.GROUP_ID:
        scheduler.add_job(
            lambda: send_digest(bot),
            trigger="cron",
            hour=Config.DIGEST_HOUR,
            minute=Config.DIGEST_MINUTE,
            id="daily_digest",
            replace_existing=True,
        )

    scheduler.start()
    logger.info("Scheduler started")
    return scheduler


def send_digest(bot: TeleBot) -> None:
    summary = build_summary(Config.GROUP_ID)
    bot.send_message(Config.GROUP_ID, summary)

