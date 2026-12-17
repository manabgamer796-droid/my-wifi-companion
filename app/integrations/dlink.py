
from app.integrations.base import RouterAdapter


class DLinkAdapter(RouterAdapter):

    def get_status(self) -> dict:
        return {
            "brand": "D-Link",
            "status": "not_configured",
            "message": "D-Link router integration is not configured"
        }

    def get_connected_devices(self) -> list[dict]:
        return []

    def get_wifi_settings(self) -> dict:
        return {
            "ssid": "Not available",
            "security": "Not available"
        }
