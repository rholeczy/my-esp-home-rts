from fastapi import APIRouter, Depends, HTTPException, Request, Response, status
from sqlalchemy.orm import Session

from app.core.database import get_session
from app.dependencies import get_current_user
from app.models import User
from app.schemas import PasswordChange, UserRead, UserUpdate
from app.services import activity, profile
from app.services.auth import AccountLocked, InvalidCredentials

router = APIRouter(prefix="/me", tags=["profile"])


@router.get("", response_model=UserRead)
def read_me(user: User = Depends(get_current_user)):
    return profile.to_read(user)


@router.patch("", response_model=UserRead)
def update_me(
    changes: UserUpdate,
    user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    previous = user.username
    try:
        updated = profile.update_profile(session, user, changes)
    except profile.ProfileConflict:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Username or email already used")

    renamed = f" (was {previous})" if updated.username != previous else ""
    activity.record("account", f"Profile updated{renamed}", username=updated.username)
    return profile.to_read(updated)


@router.put("/password", status_code=status.HTTP_204_NO_CONTENT)
def change_password(
    payload: PasswordChange,
    user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    try:
        profile.change_password(session, user, payload.current_password, payload.new_password)
    except InvalidCredentials:
        activity.record("account", "Password change refused: wrong current password", "warning", user.username)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Current password is incorrect")
    except AccountLocked:
        activity.record("account", "Account locked after too many failed attempts", "warning", user.username)
        raise HTTPException(
            status_code=status.HTTP_423_LOCKED,
            detail="Account locked after too many failed attempts",
        )
    activity.record("account", "Password changed", username=user.username)


@router.get("/avatar")
def read_avatar(user: User = Depends(get_current_user)):
    if user.avatar is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No avatar")
    return Response(user.avatar, media_type="image/png", headers={"Cache-Control": "private, no-cache"})


@router.put("/avatar", response_model=UserRead)
async def upload_avatar(
    request: Request,
    user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    declared = request.headers.get("content-length")
    if declared and declared.isdigit() and int(declared) > profile.MAX_AVATAR_BYTES:
        raise HTTPException(status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE, detail="Image too large")

    data = b""
    async for chunk in request.stream():
        data += chunk
        if len(data) > profile.MAX_AVATAR_BYTES:
            raise HTTPException(status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE, detail="Image too large")

    try:
        profile.set_avatar(session, user, data)
    except profile.InvalidImage:
        raise HTTPException(status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE, detail="Not a valid image")
    activity.record("account", "Profile photo changed", username=user.username)
    return profile.to_read(user)


@router.delete("/avatar", response_model=UserRead)
def delete_avatar(user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    profile.remove_avatar(session, user)
    activity.record("account", "Profile photo removed", username=user.username)
    return profile.to_read(user)
