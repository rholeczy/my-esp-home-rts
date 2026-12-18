from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_session
from app.services import activity
from app.schemas import LoginRequest, TokenResponse
from app.services.auth import AccountLocked, InvalidCredentials, authenticate
from app.services.security import create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=TokenResponse)
def login(credentials: LoginRequest, session: Session = Depends(get_session)):
    try:
        user = authenticate(session, credentials.username, credentials.password)
    except InvalidCredentials:
        activity.record("auth", "Failed sign-in", "warning", credentials.username)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
        )
    except AccountLocked:
        activity.record("auth", "Sign-in refused: account locked", "warning", credentials.username)
        raise HTTPException(
            status_code=status.HTTP_423_LOCKED,
            detail="Account locked after too many failed attempts",
        )

    activity.record("auth", "Signed in", username=user.username)
    token, expires_in = create_access_token(user.id)
    return TokenResponse(access_token=token, expires_in=expires_in)

