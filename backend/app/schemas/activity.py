from datetime import date, datetime, timezone

from pydantic import BaseModel, field_validator


class LogRead(BaseModel):
    id: int
    created_at: datetime
    level: str
    category: str
    message: str
    username: str | None

    @field_validator("created_at")
    @classmethod
    def as_utc(cls, value: datetime) -> datetime:
        # Some databases return naive datetimes; they are stored in UTC.
        return value.replace(tzinfo=timezone.utc) if value.tzinfo is None else value


class LogDay(BaseModel):
    date: date
    count: int
