.PHONY: build up down logs worker bot

build:
	docker compose build

up:
	docker compose up -d --build

down:
	docker compose down

logs:
	docker compose logs -f

worker:
	celery -A app.workers.celery_app worker --loglevel=info

bot:
	python -m app.bot.main

