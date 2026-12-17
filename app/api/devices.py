from fastapi import APIRouter

from app.services.devices import get_connected_devices
from app.services.history import save_device_history

router = APIRouter(
    prefix="/devices",
    tags=["Devices"]
)


@router.get("/")
def connected_devices():
    devices = get_connected_devices()

    connected_count = sum(
        1 for device in devices if device.connected
    )

    device_records = [
        {
            "name": getattr(device, "name", "Unknown"),
            "ip_address": getattr(device, "ip_address", "Unknown"),
            "mac_address": getattr(device, "mac_address", None),
            "connected": getattr(device, "connected", True)
        }
        for device in devices
    ]

    save_device_history(device_records)

    return {
        "total_detected": len(devices),
        "connected": connected_count,
        "not_connected": len(devices) - connected_count,
        "devices": devices
    }
