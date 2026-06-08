#!/usr/bin/env bash
set -Eeuo pipefail

APP_NAME="${APP_NAME:-enterprise-summary-bot}"
INSTALL_DIR="${INSTALL_DIR:-$HOME/$APP_NAME}"
REPO_URL="${REPO_URL:-}"
REPO_BRANCH="${REPO_BRANCH:-main}"

info() {
  printf '\033[1;34m==>\033[0m %s\n' "$1"
}

warn() {
  printf '\033[1;33mWARN:\033[0m %s\n' "$1"
}

fail() {
  printf '\033[1;31mERROR:\033[0m %s\n' "$1" >&2
  exit 1
}

need_command() {
  command -v "$1" >/dev/null 2>&1 || fail "Command '$1' is required."
}

prompt_secret() {
  local label="$1"
  local value=""
  [ -r /dev/tty ] || fail "Interactive terminal is required."
  while [ -z "$value" ]; do
    printf '%s: ' "$label" >/dev/tty
    IFS= read -r -s value </dev/tty
    printf '\n' >/dev/tty
  done
  printf '%s' "$value"
}

prompt_value() {
  local label="$1"
  local default_value="${2:-}"
  local value=""
  [ -r /dev/tty ] || fail "Interactive terminal is required."

  if [ -n "$default_value" ]; then
    printf '%s [%s]: ' "$label" "$default_value" >/dev/tty
    IFS= read -r value </dev/tty
    printf '%s' "${value:-$default_value}"
  else
    while [ -z "$value" ]; do
      printf '%s: ' "$label" >/dev/tty
      IFS= read -r value </dev/tty
    done
    printf '%s' "$value"
  fi
}

ensure_docker() {
  if ! command -v docker >/dev/null 2>&1; then
    fail "Docker is not installed. Install Docker first: https://docs.docker.com/engine/install/"
  fi

  if ! docker compose version >/dev/null 2>&1; then
    fail "Docker Compose plugin is not installed. Install Docker Compose first."
  fi
}

download_project() {
  if [ -f "docker-compose.yml" ] && [ -d "app" ]; then
    info "Using current project directory: $(pwd)"
    return
  fi

  [ -n "$REPO_URL" ] || fail "REPO_URL is empty. Run from the project directory or pass REPO_URL=https://github.com/user/repo.git"
  need_command git

  if [ -d "$INSTALL_DIR/.git" ]; then
    info "Updating existing project in $INSTALL_DIR"
    git -C "$INSTALL_DIR" fetch origin "$REPO_BRANCH"
    git -C "$INSTALL_DIR" checkout "$REPO_BRANCH"
    git -C "$INSTALL_DIR" pull --ff-only origin "$REPO_BRANCH"
  else
    info "Cloning project to $INSTALL_DIR"
    git clone --branch "$REPO_BRANCH" "$REPO_URL" "$INSTALL_DIR"
  fi

  cd "$INSTALL_DIR"
}

write_env() {
  local bot_token="$1"
  local openai_api_key="$2"
  local group_id="$3"
  local summary_hours="$4"
  local digest_hour="$5"
  local digest_minute="$6"
  local timezone="$7"

  umask 077
  cat > .env <<EOF_ENV
BOT_TOKEN=$bot_token
OPENAI_API_KEY=$openai_api_key
OPENAI_MODEL=gpt-4o-mini

POSTGRES_DB=summary
POSTGRES_USER=summary
POSTGRES_PASSWORD=summary
POSTGRES_HOST=postgres
POSTGRES_PORT=5432

REDIS_URL=redis://redis:6379/0

GROUP_ID=$group_id
SUMMARY_HOURS=$summary_hours
DIGEST_HOUR=$digest_hour
DIGEST_MINUTE=$digest_minute
TIMEZONE=$timezone
EOF_ENV
}

main() {
  info "Enterprise Summary Bot VPS installer"
  ensure_docker
  download_project

  info "Enter bot settings"
  local bot_token
  local openai_api_key
  local group_id
  local summary_hours
  local digest_hour
  local digest_minute
  local timezone

  bot_token="$(prompt_secret "Telegram bot token")"
  openai_api_key="$(prompt_secret "OpenAI API key")"
  group_id="$(prompt_value "Telegram group id, for example -1001234567890")"
  summary_hours="$(prompt_value "Summary period in hours" "24")"
  digest_hour="$(prompt_value "Daily digest hour" "9")"
  digest_minute="$(prompt_value "Daily digest minute" "0")"
  timezone="$(prompt_value "Timezone" "Europe/Moscow")"

  info "Writing .env"
  write_env "$bot_token" "$openai_api_key" "$group_id" "$summary_hours" "$digest_hour" "$digest_minute" "$timezone"

  info "Starting Docker Compose stack"
  docker compose up -d --build

  info "Done"
  docker compose ps
  printf '\nUse this command to view logs:\n  cd %s && docker compose logs -f\n' "$(pwd)"
}

main "$@"
