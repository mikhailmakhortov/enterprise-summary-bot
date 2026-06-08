import os


class Config:
    BOT_TOKEN = os.getenv("BOT_TOKEN")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

    POSTGRES_DB = os.getenv("POSTGRES_DB", "summary")
    POSTGRES_USER = os.getenv("POSTGRES_USER", "summary")
    POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "summary")
    POSTGRES_HOST = os.getenv("POSTGRES_HOST", "postgres")
    POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5432")

    POSTGRES_URL = os.getenv(
        "POSTGRES_URL",
        f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}"
        f"@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}",
    )

    REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")
    GROUP_ID = os.getenv("GROUP_ID")

    SUMMARY_HOURS = int(os.getenv("SUMMARY_HOURS", "24"))
    DIGEST_HOUR = int(os.getenv("DIGEST_HOUR", "9"))
    DIGEST_MINUTE = int(os.getenv("DIGEST_MINUTE", "0"))
    TIMEZONE = os.getenv("TIMEZONE", "Europe/Moscow")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

