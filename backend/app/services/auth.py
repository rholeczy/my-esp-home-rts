from datetime import datetime, timezone

from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.core.config import ADMIN_PASSWORD, ADMIN_USERNAME, MAX_FAILED_ATTEMPTS
from app.core.database import engine
from app.models import User
from app.services.security import burn_password_check, hash_password, verify_password

MIN_PASSWORD_LENGTH = 12


class InvalidCredentials(Exception):
    pass


class AccountLocked(Exception):
    pass


def normalize_username(username: str) -> str:
    return username.strip().lower()


def authenticate(session: Session, identifier: str, password: str) -> User:
    """Sign in with a username or an email address (usernames cannot contain '@')."""
    login = normalize_username(identifier)
    # Row lock so concurrent attempts cannot bypass the attempts counter.
    user = session.scalar(
        select(User).where(or_(User.username == login, User.email == login)).with_for_update()
    )

    if user is None:
        burn_password_check(password)
        raise InvalidCredentials

    if user.is_locked:
        raise AccountLocked

    check_password(session, user, password)
    return user


def check_password(session: Session, user: User, password: str) -> None:
    """Verify a password, counting failures and locking the account at the limit."""
    if verify_password(user.password_hash, password):
        user.failed_attempts = 0
        session.commit()
        return

    user.failed_attempts += 1
    if user.failed_attempts >= MAX_FAILED_ATTEMPTS:
        user.is_locked = True
        user.locked_at = datetime.now(timezone.utc)
    session.commit()

    if user.is_locked:
        raise AccountLocked
    raise InvalidCredentials


def seed_admin() -> None:
    """Create the admin account from the environment when no user exists yet.

    Existing accounts are never modified or recreated, even if they were renamed.
    """
    with Session(engine) as session:
        if session.scalar(select(User.id).limit(1)) is not None:
            return

        if not ADMIN_USERNAME or not ADMIN_PASSWORD:
            print("WARNING: no user exists. Set ADMIN_USERNAME and ADMIN_PASSWORD in .env.")
            return

        if len(ADMIN_PASSWORD) < MIN_PASSWORD_LENGTH:
            raise RuntimeError(f"ADMIN_PASSWORD must be at least {MIN_PASSWORD_LENGTH} characters.")

        username = normalize_username(ADMIN_USERNAME)
        session.add(User(username=username, password_hash=hash_password(ADMIN_PASSWORD), is_admin=True))
        session.commit()
        print(f"Admin account '{username}' created.")
