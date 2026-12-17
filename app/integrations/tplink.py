
import requests
from typing import Any

from app.integrations.base import RouterAdapter
from app.core.config import ROUTER_IP


class TPLinkAdapter(RouterAdapter):

    def get_status(self) -> dict[str, Any]:
        if not ROUTER_IP:
            return {
                "brand": "TP-Link",
                "status": "not_configured",
                "message": "Router IP is not configured"
            }

        try:
            response = requests.get(
                f"http://{ROUTER_IP}",
                timeout=3
            )

            if 200 <= response.status_code < 400:
                return {
                    "brand": "TP-Link",
                    "status": "reachable",
                    "http_status": response.status_code,
                    "message": "Router web interface responded"
                }

            return {
                "brand": "TP-Link",
                "status": "http_error",
                "http_status": response.status_code,
                "message": "Router web interface returned an HTTP error"
            }

        except requests.Timeout:
            return {
                "brand": "TP-Link",
                "status": "timeout",
                "message": "Router connection timed out"
            }

        except requests.ConnectionError:
            return {
                "brand": "TP-Link",
                "status": "unreachable",
                "message": "Router could not be reached"
            }

        except requests.RequestException:
            return {
                "brand": "TP-Link",
                "status": "error",
                "message": "Router connection error"
            }

    def get_connected_devices(self) -> list[dict[str, Any]]:
        return []

    def get_wifi_settings(self) -> dict[str, Any]:
        return {
            "ssid": "Not available",
            "security": "Not available"
        }

