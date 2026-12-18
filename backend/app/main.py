import asyncio
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI

from app.core.config import ROOT_PATH
from app.core.database import engine, init_db
from app.dependencies import get_current_user
from app.routers import admin, auth, device, docs, health, profile, schedules, shutters
from app.services.activity import run_retention
from app.services.auth import seed_admin
from app.services.scheduler import scheduler


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    seed_admin()
    tasks = [asyncio.create_task(scheduler.run()), asyncio.create_task(run_retention())]
    yield
    for task in tasks:
        task.cancel()
    engine.dispose()


app = FastAPI(
    title="MY-ESP-HOME-RTS API",
    version="0.5.0",
    lifespan=lifespan,
    root_path=ROOT_PATH,
    docs_url=None,
    redoc_url=None,
)

# Open: API docs, login, and the ESP32 WebSocket (the device cannot send a token).
app.include_router(docs.router)
app.include_router(auth.router)
app.include_router(device.router)

# Everything else requires a valid token.
protected = [Depends(get_current_user)]
app.include_router(health.router, dependencies=protected)
app.include_router(profile.router)
app.include_router(admin.router)
app.include_router(shutters.router, dependencies=protected)
app.include_router(schedules.router, dependencies=protected)
