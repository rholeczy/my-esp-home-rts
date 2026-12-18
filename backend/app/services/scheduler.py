import asyncio
import datetime as dt
import logging
from dataclasses import dataclass
from zoneinfo import ZoneInfo

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import TIMEZONE
from app.core.database import engine
from app.models import Schedule, Shutter
from app.services import activity
from app.services.commands import NoDeviceConnected, send_many
from app.services.device import DeviceConnection, device

logger = logging.getLogger("uvicorn.error")

TICK_SECONDS = 15


@dataclass(frozen=True)
class Job:
    label: str
    action: str
    shutter_ids: list[int]


def claim_due_jobs(session: Session, now: dt.datetime) -> list[Job]:
    """Return the schedules due at `now` and mark them as run.

    Marking before sending means a schedule is never sent twice, at the cost of
    skipping it if the device is offline at that minute.
    """
    existing_ids = sorted(session.scalars(select(Shutter.id)).all())
    jobs: list[Job] = []

    for schedule in session.scalars(select(Schedule).where(Schedule.enabled.is_(True))):
        if (schedule.time.hour, schedule.time.minute) != (now.hour, now.minute):
            continue
        if schedule.days and now.weekday() not in schedule.days:
            continue
        if schedule.last_run_on == now.date():
            continue

        schedule.last_run_on = now.date()
        if not schedule.days:
            schedule.enabled = False

        # Shutters deleted since the schedule was saved are ignored.
        wanted = existing_ids if schedule.shutter_ids is None else schedule.shutter_ids
        ids = [shutter_id for shutter_id in wanted if shutter_id in existing_ids]
        jobs.append(Job(schedule.label or f"{schedule.time:%H:%M}", schedule.action, ids))

    session.commit()
    return jobs


class Scheduler:
    def __init__(self, connection: DeviceConnection, timezone: str = TIMEZONE) -> None:
        self._device = connection
        self._zone = ZoneInfo(timezone)

    def _claim(self, now: dt.datetime) -> list[Job]:
        with Session(engine) as session:
            return claim_due_jobs(session, now)

    async def tick(self, now: dt.datetime | None = None) -> None:
        now = now or dt.datetime.now(self._zone)
        for job in await asyncio.to_thread(self._claim, now):
            try:
                sent = await send_many(self._device, job.shutter_ids, job.action)
                logger.info("Schedule '%s': %s sent to %d shutter(s).", job.label, job.action, sent)
                await activity.arecord("schedule", f"Schedule {job.label} ran: {job.action} sent to {sent} shutter(s)")
            except NoDeviceConnected:
                logger.warning("Schedule '%s' skipped: no device connected.", job.label)
                await activity.arecord("schedule", f"Schedule {job.label} skipped: no device connected", "warning")
            except Exception:
                logger.exception("Schedule '%s' failed.", job.label)
                await activity.arecord("schedule", f"Schedule {job.label} failed", "error")

    async def run(self) -> None:
        while True:
            try:
                await self.tick()
            except asyncio.CancelledError:
                raise
            except Exception:
                logger.exception("Scheduler tick failed.")
            await asyncio.sleep(TICK_SECONDS)


scheduler = Scheduler(device)
