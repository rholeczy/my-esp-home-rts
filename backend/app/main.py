from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import ROOT_PATH
from app.core.database import engine, init_db
from app.routers import device, docs, health, shutters


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    yield
    engine.dispose()


app = FastAPI(
    title="MY-ESP-HOME-RTS API",
    version="0.2.0",
    lifespan=lifespan,
    root_path=ROOT_PATH,
    docs_url=None,
    redoc_url=None,
)

app.include_router(docs.router)
app.include_router(health.router)
app.include_router(shutters.router)
app.include_router(device.router)
