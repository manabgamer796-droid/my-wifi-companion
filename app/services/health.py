
from datetime import datetime, timezone
import platform


def get_project_health():
    return {
        "project": "My WiFi Companion",
        "status": "healthy",
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "runtime": {
            "python_version": platform.python_version(),
            "operating_system": platform.system(),
            "architecture": platform.machine()
        },
        "components": {
            "api": "available",
            "network_diagnostics": "available",
            "wifi_detection": "limited_by_environment",
            "router_authentication": "not_configured"
        }
    }
