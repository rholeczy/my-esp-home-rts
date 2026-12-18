from io import BytesIO

from PIL import Image, ImageOps, UnidentifiedImageError
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import User
from app.schemas import UserRead, UserUpdate
from app.services.auth import check_password, normalize_username
from app.services.security import hash_password

AVATAR_SIZE = 256
MAX_AVATAR_BYTES = 5 * 1024 * 1024


class ProfileConflict(Exception):
    pass


class InvalidImage(Exception):
    pass


def to_read(user: User) -> UserRead:
    return UserRead(username=user.username, email=user.email, has_avatar=user.avatar is not None, is_admin=user.is_admin)


def update_profile(session: Session, user: User, changes: UserUpdate) -> User:
    sent = changes.model_fields_set

    if "username" in sent and changes.username is not None:
        user.username = normalize_username(changes.username)
    if "email" in sent:
        user.email = changes.email

    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise ProfileConflict
    return user


def change_password(session: Session, user: User, current_password: str, new_password: str) -> None:
    # Wrong guesses count towards the lockout, like at login.
    locked = session.scalar(select(User).where(User.id == user.id).with_for_update())
    check_password(session, locked, current_password)
    locked.password_hash = hash_password(new_password)
    session.commit()


def set_avatar(session: Session, user: User, data: bytes) -> None:
    user.avatar = _square_png(data)
    session.commit()


def remove_avatar(session: Session, user: User) -> None:
    user.avatar = None
    session.commit()


def _square_png(data: bytes) -> bytes:
    try:
        with Image.open(BytesIO(data)) as source:
            image = ImageOps.exif_transpose(source)
            image = image.convert("RGBA")
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError):
        raise InvalidImage

    image = ImageOps.fit(image, (AVATAR_SIZE, AVATAR_SIZE), Image.Resampling.LANCZOS)
    output = BytesIO()
    image.save(output, format="PNG", optimize=True)
    return output.getvalue()
