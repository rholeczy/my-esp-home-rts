import os
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from dotenv import load_dotenv
from sqlalchemy.engine import URL

# Load the project-level .env when running outside Docker. Variables already
# set in the environment (e.g. by docker compose) are never overridden.
load_dotenv(Path(__file__).resolve().parents[3] / ".env")


def _required(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing environment variable {name}. See .env.example.")
    return value


def _database_url() -> str | URL:
    explicit_url = os.getenv("DATABASE_URL")
    if explicit_url:
        return explicit_url

    # URL.create() escapes special characters in the password.
    return URL.create(
        "postgresql+psycopg",
        username=_required("POSTGRES_USER"),
        password=_required("POSTGRES_PASSWORD"),
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=int(os.getenv("POSTGRES_PORT", "5432")),
        database=_required("POSTGRES_DB"),
    )


DATABASE_URL = _database_url()


def _secret_key() -> str:
    value = _required("SECRET_KEY")
    if len(value) < 32:
        raise RuntimeError("SECRET_KEY must be at least 32 characters. See .env.example.")
    return value


# Signs the login tokens: changing it logs everyone out.
SECRET_KEY = _secret_key()
ACCESS_TOKEN_EXPIRE_DAYS = 30
MAX_FAILED_ATTEMPTS = 5

# Optional: creates the admin account at startup when it does not exist yet.
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")

# The API is published behind Nginx under this prefix.
# Can be set to an empty string if not needed.
ROOT_PATH = "/my-esp-home-rts"

STATIC_DIR = Path(__file__).resolve().parent.parent / "static"

# Schedules run on this wall clock (IANA name, e.g. Europe/Paris).
TIMEZONE = os.getenv("TIMEZONE", "Europe/Paris")
try:
    ZoneInfo(TIMEZONE)
except (ZoneInfoNotFoundError, ValueError):
    raise RuntimeError(f"Unknown TIMEZONE '{TIMEZONE}'. Use an IANA name such as Europe/Paris.")

# Activity logs older than this are deleted automatically.
LOG_RETENTION_DAYS = 7
