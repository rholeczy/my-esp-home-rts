from datetime import date, datetime, time, timedelta, timezone
from typing import Literal
from zoneinfo import ZoneInfo

from fastapi import APIRouter, Depends, Query
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.config import LOG_RETENTION_DAYS, TIMEZONE
from app.core.database import get_session
from app.dependencies import require_admin
from app.models import ActivityLog
from app.schemas import LogDay, LogRead

router = APIRouter(prefix="/admin", tags=["admin"], dependencies=[Depends(require_admin)])

ZONE = ZoneInfo(TIMEZONE)


def _day_bounds(day: date) -> tuple[datetime, datetime]:
    """UTC bounds of a local day (logs are stored in UTC)."""
    start = datetime.combine(day, time.min, tzinfo=ZONE).astimezone(timezone.utc)
    end = datetime.combine(day + timedelta(days=1), time.min, tzinfo=ZONE).astimezone(timezone.utc)
    return start, end


@router.get("/logs/days", response_model=list[LogDay])
def list_log_days(session: Session = Depends(get_session)):
    """The days still kept (today included), newest first, with their log count."""
    today = datetime.now(ZONE).date()
    days = []
    for offset in range(LOG_RETENTION_DAYS + 1):
        day = today - timedelta(days=offset)
        start, end = _day_bounds(day)
        count = session.scalar(
            select(func.count()).select_from(ActivityLog).where(ActivityLog.created_at >= start, ActivityLog.created_at < end)
        )
        days.append(LogDay(date=day, count=count or 0))
    return days


@router.get("/logs", response_model=list[LogRead])
def list_logs(
    day: date | None = Query(default=None, alias="date"),
    level: Literal["info", "warning", "error"] | None = None,
    limit: int = Query(default=500, ge=1, le=1000),
    session: Session = Depends(get_session),
):
    start, end = _day_bounds(day or datetime.now(ZONE).date())
    query = select(ActivityLog).where(ActivityLog.created_at >= start, ActivityLog.created_at < end)
    if level:
        query = query.where(ActivityLog.level == level)
    return session.scalars(query.order_by(ActivityLog.created_at.desc(), ActivityLog.id.desc()).limit(limit)).all()
