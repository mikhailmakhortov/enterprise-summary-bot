# Enterprise Summary Bot

Production-ready Telegram bot that stores group messages in PostgreSQL and builds structured summaries with OpenAI.

## Stack

- Telegram bot via `pyTelegramBotAPI`
- PostgreSQL for message storage
- Redis for Celery broker/backend
- Celery worker for async summary jobs
- APScheduler for scheduled daily digests
- Docker Compose deployment

## Project Structure

```text
app/
  bot/
  core/
  db/
  services/
  workers/
  utils/
docker/
migrations/
```

## Configuration

Copy the example environment file and fill in credentials:

```bash
cp .env.example .env
```

Required values:

- `BOT_TOKEN` - Telegram bot token from BotFather
- `OPENAI_API_KEY` - OpenAI API key
- `GROUP_ID` - Telegram group/channel id for scheduled digest

## Run With Docker

```bash
docker compose up -d --build
```

View logs:

```bash
docker compose logs -f
```

## One-Command VPS Install

After publishing this repository to GitHub, replace `yourname/summary-bot` with your real repository and run on the VPS:

```bash
curl -fsSL https://raw.githubusercontent.com/yourname/summary-bot/main/scripts/install.sh | REPO_URL=https://github.com/yourname/summary-bot.git bash
```

The installer asks for:

- Telegram bot token
- OpenAI API key
- Telegram group id
- summary period and digest time

Then it creates `.env` and runs:

```bash
docker compose up -d --build
```

If the project is already copied to the VPS, run from the project directory:

```bash
bash scripts/install.sh
```

## Manual Summary

Send `/summary` in a chat where the bot is present. The bot summarizes messages from the last `SUMMARY_HOURS` hours.

## Scheduled Digest

The bot sends a digest to `GROUP_ID` every day at `DIGEST_HOUR:DIGEST_MINUTE` in `TIMEZONE`.
