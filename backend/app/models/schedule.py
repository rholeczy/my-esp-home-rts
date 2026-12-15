import datetime as dt

from sqlalchemy import JSON, Boolean, Date, String, Time
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Schedule(Base):
    __tablename__ = "schedules"

    id: Mapped[int] = mapped_column(primary_key=True)
    label: Mapped[str] = mapped_column(String(80), nullable=False, default="")
    # Wall-clock time in the configured TIMEZONE.
    time: Mapped[dt.time] = mapped_column(Time, nullable=False)
    # Weekdays, Monday = 0. Empty means "once": it disables itself after running.
    days: Mapped[list[int]] = mapped_column(JSON, nullable=False, default=list)
    action: Mapped[str] = mapped_column(String(8), nullable=False)
    enabled: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    # None means every shutter, including the ones added later.
    shutter_ids: Mapped[list[int] | None] = mapped_column(JSON(none_as_null=True), nullable=True)
    # Local date of the last run, so a schedule never fires twice in a day.
    last_run_on: Mapped[dt.date | None] = mapped_column(Date, nullable=True)
