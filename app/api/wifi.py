
from fastapi import APIRouter

from app.services.wifi import get_wifi_settings

router = APIRouter(
    prefix="/wifi",
    tags=["WiFi"]
)


@router.get("/settings")
def wifi_settings():
    settings = get_wifi_settings()

    return {
        "wifi": settings,
        "available": settings["status"] == "Detected"
    }
