from typing import Generator

from sqlalchemy import create_engine, inspect, text
from sqlalchemy.orm import DeclarativeBase, Session

from app.core.config import DATABASE_URL

engine = create_engine(DATABASE_URL)


class Base(DeclarativeBase):
    pass


def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session


def init_db() -> None:
    # Imported here so every model is registered on Base before create_all().
    from app import models  # noqa: F401

    Base.metadata.create_all(engine)
    _add_missing_columns()


def _add_missing_columns() -> None:
    # create_all() does not alter existing tables: add columns introduced later.
    from app.models.shutter import DEFAULT_ICON

    columns = {column["name"] for column in inspect(engine).get_columns("shutters")}
    if "icon" not in columns:
        with engine.begin() as connection:
            connection.execute(
                text(
                    "ALTER TABLE shutters "
                    f"ADD COLUMN icon VARCHAR(40) NOT NULL DEFAULT '{DEFAULT_ICON}'"
                )
            )
