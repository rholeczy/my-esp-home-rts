import asyncio
from typing import Iterable

from app.services.device import DeviceConnection

# Pause between two shutters so the RTS radio frames do not overlap.
GAP_SECONDS = 0.4


class NoDeviceConnected(Exception):
    pass


async def send_command(device: DeviceConnection, shutter_id: int, action: str) -> dict:
    if not device.connected:
        raise NoDeviceConnected

    payload = {"type": "command", "shutter_id": shutter_id, "action": action}
    await device.send_json(payload)
    return payload


async def send_many(
    device: DeviceConnection, shutter_ids: Iterable[int], action: str, gap: float = GAP_SECONDS
) -> int:
    sent = 0
    for shutter_id in shutter_ids:
        if sent:
            await asyncio.sleep(gap)
        await send_command(device, shutter_id, action)
        sent += 1
    return sent
