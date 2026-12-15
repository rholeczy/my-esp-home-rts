from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.database import get_session
from app.models import Shutter
from app.schemas import ShutterCreate, ShutterRead, ShutterUpdate
from app.services import commands
from app.services.device import device

router = APIRouter(prefix="/shutters", tags=["shutters"])


@router.get("", response_model=list[ShutterRead])
def list_shutters(session: Session = Depends(get_session)):
    return session.scalars(select(Shutter).order_by(Shutter.id)).all()


@router.post("", response_model=ShutterRead, status_code=201)
def create_shutter(shutter: ShutterCreate, session: Session = Depends(get_session)):
    new_shutter = Shutter(id=shutter.id, name=shutter.name.strip(), icon=shutter.icon)

    if not new_shutter.name:
        raise HTTPException(status_code=422, detail="Shutter name cannot be empty")

    session.add(new_shutter)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code=409, detail="Shutter ID already exists")
    session.refresh(new_shutter)
    return new_shutter


@router.put("/{shutter_id}", response_model=ShutterRead)
def update_shutter(
    shutter_id: int,
    payload: ShutterUpdate,
    session: Session = Depends(get_session),
):
    shutter = session.get(Shutter, shutter_id)
    if shutter is None:
        raise HTTPException(status_code=404, detail="Shutter not found")

    name = payload.name.strip()
    if not name:
        raise HTTPException(status_code=422, detail="Shutter name cannot be empty")

    if payload.id != shutter_id and session.get(Shutter, payload.id) is not None:
        raise HTTPException(status_code=409, detail="Shutter ID already exists")

    shutter.id = payload.id
    shutter.name = name
    shutter.icon = payload.icon
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code=409, detail="Shutter ID already exists")
    session.refresh(shutter)
    return shutter


@router.delete("/{shutter_id}", status_code=204)
def delete_shutter(shutter_id: int, session: Session = Depends(get_session)):
    shutter = session.get(Shutter, shutter_id)
    if shutter is None:
        raise HTTPException(status_code=404, detail="Shutter not found")

    session.delete(shutter)
    session.commit()
    return Response(status_code=204)


# Declared before "/{shutter_id}/{command}" so "all" is not parsed as an ID.
@router.post("/all/{command}")
async def send_command_to_all(command: Literal["up", "down", "my"], session: Session = Depends(get_session)):
    shutter_ids = session.scalars(select(Shutter.id).order_by(Shutter.id)).all()

    try:
        sent = await commands.send_many(device, shutter_ids, command)
    except commands.NoDeviceConnected:
        raise HTTPException(status_code=503, detail="No device connected")

    return {"status": "sent", "command": command, "shutters": sent}


@router.post("/{shutter_id}/{command}")
async def send_command(
    shutter_id: int,
    command: Literal["up", "down", "my"],
    session: Session = Depends(get_session),
):
    if session.get(Shutter, shutter_id) is None:
        raise HTTPException(status_code=404, detail="Shutter not found")

    try:
        payload = await commands.send_command(device, shutter_id, command)
    except commands.NoDeviceConnected:
        raise HTTPException(status_code=503, detail="No device connected")

    return {"status": "sent", "command": payload}
