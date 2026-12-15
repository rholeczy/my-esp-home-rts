from app.schemas.auth import LoginRequest, PasswordChange, TokenResponse, UserRead, UserUpdate
from app.schemas.schedule import ScheduleRead, ScheduleToggle, ScheduleWrite
from app.schemas.shutter import ShutterCreate, ShutterRead, ShutterUpdate

__all__ = [
    "LoginRequest",
    "PasswordChange",
    "ScheduleRead",
    "ScheduleToggle",
    "ScheduleWrite",
    "ShutterCreate",
    "ShutterRead",
    "ShutterUpdate",
    "TokenResponse",
    "UserRead",
    "UserUpdate",
]
