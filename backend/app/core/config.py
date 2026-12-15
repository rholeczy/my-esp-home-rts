import os
from pathlib import Path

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

# The API is published behind Nginx under this prefix.
# Can be set to an empty string if not needed.
ROOT_PATH = "/my-esp-home-rts"

STATIC_DIR = Path(__file__).resolve().parent.parent / "static"
