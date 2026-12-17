from fastapi import APIRouter, HTTPException

from app.integrations.manager import get_router_adapter

router = APIRouter(
    prefix="/integrations",
    tags=["Router Integrations"]
)


@router.get("/{brand}")
def get_integration(brand: str):
    try:
        adapter = get_router_adapter(brand)
        return {
            "brand": brand,
            "status": adapter.get_status(),
            "connected_devices": adapter.get_connected_devices(),
            "wifi_settings": adapter.get_wifi_settings()
        }
    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )
