from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base

# Material icon name chosen in the UI (e.g. "weekend", "bed").
DEFAULT_ICON = "blinds"


class Shutter(Base):
    __tablename__ = "shutters"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80), nullable=False)
    icon: Mapped[str] = mapped_column(
        String(40), nullable=False, default=DEFAULT_ICON, server_default=DEFAULT_ICON
    )
