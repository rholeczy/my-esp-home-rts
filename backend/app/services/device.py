from fastapi import WebSocket


class DeviceConnection:
    """Holds the WebSocket of the ESP32 currently connected, if any."""

    def __init__(self) -> None:
        self._websocket: WebSocket | None = None

    @property
    def connected(self) -> bool:
        return self._websocket is not None

    async def attach(self, websocket: WebSocket) -> None:
        await websocket.accept()
        self._websocket = websocket

    def detach(self, websocket: WebSocket) -> None:
        if self._websocket is websocket:
            self._websocket = None

    async def send_json(self, payload: dict) -> None:
        if self._websocket is None:
            raise RuntimeError("No device connected")
        await self._websocket.send_json(payload)


device = DeviceConnection()
