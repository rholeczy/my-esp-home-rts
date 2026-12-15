import datetime as dt

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from zoneinfo import ZoneInfo

from app.core.config import TIMEZONE
from app.core.database import get_session
from app.models import Schedule, Shutter
from app.schemas import ScheduleRead, ScheduleToggle, ScheduleWrite

router = APIRouter(prefix="/schedules", tags=["schedules"])


def _read(schedule: Schedule) -> ScheduleRead:
    return ScheduleRead(
        id=schedule.id,
        label=schedule.label,
        time=schedule.time.strftime("%H:%M"),
        days=schedule.days,
        action=schedule.action,
        shutter_ids=schedule.shutter_ids,
        enabled=schedule.enabled,
    )


def _apply(schedule: Schedule, payload: ScheduleWrite, session: Session) -> None:
    if payload.shutter_ids is not None:
        known = set(session.scalars(select(Shutter.id)).all())
        if not set(payload.shutter_ids) <= known:
            raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Unknown shutter")

    hour, minute = map(int, payload.time.split(":"))
    schedule.label = payload.label
    schedule.time = dt.time(hour, minute)
    schedule.days = payload.days
    schedule.action = payload.action
    schedule.shutter_ids = payload.shutter_ids
    schedule.enabled = payload.enabled
    # Saving a schedule (re)arms it, even for today
    schedule.last_run_on = None


def _get(session: Session, schedule_id: int) -> Schedule:
    schedule = session.get(Schedule, schedule_id)
    if schedule is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Schedule not found")
    return schedule


@router.get("/clock")
def clock():
    """The wall clock the schedules follow, to check the time zone."""
    return {"timezone": TIMEZONE, "now": dt.datetime.now(ZoneInfo(TIMEZONE)).isoformat(timespec="seconds")}


@router.get("", response_model=list[ScheduleRead])
def list_schedules(session: Session = Depends(get_session)):
    schedules = session.scalars(select(Schedule).order_by(Schedule.time, Schedule.id)).all()
    return [_read(schedule) for schedule in schedules]


@router.post("", response_model=ScheduleRead, status_code=status.HTTP_201_CREATED)
def create_schedule(payload: ScheduleWrite, session: Session = Depends(get_session)):
    schedule = Schedule()
    _apply(schedule, payload, session)
    session.add(schedule)
    session.commit()
    return _read(schedule)


@router.put("/{schedule_id}", response_model=ScheduleRead)
def update_schedule(schedule_id: int, payload: ScheduleWrite, session: Session = Depends(get_session)):
    schedule = _get(session, schedule_id)
    _apply(schedule, payload, session)
    session.commit()
    return _read(schedule)


@router.patch("/{schedule_id}", response_model=ScheduleRead)
def toggle_schedule(schedule_id: int, payload: ScheduleToggle, session: Session = Depends(get_session)):
    schedule = _get(session, schedule_id)
    schedule.enabled = payload.enabled
    schedule.last_run_on = None
    session.commit()
    return _read(schedule)


@router.delete("/{schedule_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_schedule(schedule_id: int, session: Session = Depends(get_session)):
    session.delete(_get(session, schedule_id))
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
