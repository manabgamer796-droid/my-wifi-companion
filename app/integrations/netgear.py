from app.integrations.base import RouterAdapter


class NetgearAdapter(RouterAdapter):

    def get_status(self) -> dict:
        return {
            "brand": "Netgear",
            "status": "not_configured",
            "message": "Netgear router integration is not configured"
        }

    def get_connected_devices(self) -> list[dict]:
        return []

    def get_wifi_settings(self) -> dict:
        return {
            "ssid": "Not available",
            "security": "Not available"
        }
