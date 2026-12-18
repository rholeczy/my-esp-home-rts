import re

from pydantic import BaseModel, Field, field_validator

USERNAME_PATTERN = r"^[A-Za-z0-9._-]{3,64}$"
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class LoginRequest(BaseModel):
    # A username or an email address.
    username: str = Field(min_length=1, max_length=254)
    password: str = Field(min_length=1, max_length=128)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int


class UserRead(BaseModel):
    username: str
    email: str | None
    has_avatar: bool
    is_admin: bool


class UserUpdate(BaseModel):
    """Only the fields that are sent are changed; an empty email removes it."""

    username: str | None = Field(default=None, pattern=USERNAME_PATTERN)
    email: str | None = Field(default=None, max_length=254)

    @field_validator("email")
    @classmethod
    def check_email(cls, value: str | None) -> str | None:
        value = (value or "").strip().lower()
        if value and not EMAIL_PATTERN.match(value):
            raise ValueError("Invalid email address")
        return value or None


class PasswordChange(BaseModel):
    current_password: str = Field(min_length=1, max_length=128)
    new_password: str = Field(min_length=12, max_length=128)
