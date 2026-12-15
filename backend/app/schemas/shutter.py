from pydantic import BaseModel, Field

from app.models.shutter import DEFAULT_ICON

ICON_PATTERN = r"^[a-z0-9_]{1,40}$"


class ShutterCreate(BaseModel):
    id: int = Field(gt=0)
    name: str = Field(min_length=1, max_length=80)
    icon: str = Field(default=DEFAULT_ICON, pattern=ICON_PATTERN)


class ShutterUpdate(BaseModel):
    id: int = Field(gt=0)
    name: str = Field(min_length=1, max_length=80)
    icon: str = Field(default=DEFAULT_ICON, pattern=ICON_PATTERN)


class ShutterRead(BaseModel):
    id: int
    name: str
    icon: str
