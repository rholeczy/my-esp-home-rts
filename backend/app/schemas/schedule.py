from typing import Literal

from pydantic import BaseModel, Field, field_validator

TIME_PATTERN = r"^([01]\d|2[0-3]):[0-5]\d$"

Action = Literal["up", "down"]


class ScheduleWrite(BaseModel):
    label: str = Field(default="", max_length=80)
    time: str = Field(pattern=TIME_PATTERN)
    # Weekdays, Monday = 0. Empty means "once".
    days: list[int] = Field(default_factory=list)
    action: Action
    # None means every shutter.
    shutter_ids: list[int] | None = None
    enabled: bool = True

    @field_validator("days")
    @classmethod
    def check_days(cls, value: list[int]) -> list[int]:
        if any(day < 0 or day > 6 for day in value):
            raise ValueError("Days must be between 0 (Monday) and 6 (Sunday)")
        return sorted(set(value))

    @field_validator("shutter_ids")
    @classmethod
    def check_shutters(cls, value: list[int] | None) -> list[int] | None:
        if value is None:
            return None
        if not value:
            raise ValueError("Select at least one shutter")
        return sorted(set(value))

    @field_validator("label")
    @classmethod
    def strip_label(cls, value: str) -> str:
        return value.strip()


class ScheduleRead(ScheduleWrite):
    id: int


class ScheduleToggle(BaseModel):
    enabled: bool
