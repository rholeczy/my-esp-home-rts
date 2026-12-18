import asyncio
import logging
from datetime import datetime, timedelta, timezone

from sqlalchemy import delete
from sqlalchemy.orm import Session

from app.core.config import LOG_RETENTION_DAYS
from app.core.database import engine
from app.models import ActivityLog

logger = logging.getLogger("uvicorn.error")

PURGE_INTERVAL_SECONDS = 3600
MAX_MESSAGE_LENGTH = 500


def record(category: str, message: str, level: str = "info", username: str | None = None) -> None:
    """Store an activity log. Logging must never break the action being logged."""
    try:
        with Session(engine) as session:
            session.add(
                ActivityLog(
                    created_at=datetime.now(timezone.utc),
                    level=level,
                    category=category,
                    message=message[:MAX_MESSAGE_LENGTH],
                    username=username[:64] if username else None,
                )
            )
            session.commit()
    except Exception:
        logger.exception("Unable to store an activity log.")


async def arecord(category: str, message: str, level: str = "info", username: str | None = None) -> None:
    await asyncio.to_thread(record, category, message, level, username)


def purge_expired(retention_days: int = LOG_RETENTION_DAYS) -> int:
    limit = datetime.now(timezone.utc) - timedelta(days=retention_days)
    with Session(engine) as session:
        result = session.execute(delete(ActivityLog).where(ActivityLog.created_at < limit))
        session.commit()
        return result.rowcount


async def run_retention() -> None:
    while True:
        try:
            removed = await asyncio.to_thread(purge_expired)
            if removed:
                logger.info("Purged %d activity log(s) older than %d days.", removed, LOG_RETENTION_DAYS)
        except asyncio.CancelledError:
            raise
        except Exception:
            logger.exception("Activity log purge failed.")
        await asyncio.sleep(PURGE_INTERVAL_SECONDS)
