from fastapi import APIRouter

from app.services.device import device

router = APIRouter(tags=["health"])


@router.get("/health")
async def health():
    return {"status": "ok", "device_connected": device.connected}
