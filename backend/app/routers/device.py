from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.services.device import device

router = APIRouter(tags=["device"])


@router.websocket("/ws/device")
async def websocket_device(websocket: WebSocket):
    await device.attach(websocket)
    print("Device connected")

    try:
        while True:
            message = await websocket.receive_text()
            print(f"Device message: {message}")
    except WebSocketDisconnect:
        print("Device disconnected")
    finally:
        device.detach(websocket)
