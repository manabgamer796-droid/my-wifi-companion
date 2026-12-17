
import subprocess
from app.services.models import WifiSettings


def get_wifi_settings():
    try:
        result = subprocess.run(
            ["nmcli", "-t", "-f", "ACTIVE,SSID,SECURITY", "dev", "wifi"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False
        )

        if result.returncode != 0:
            return {
                "ssid": "Unavailable",
                "security": "Unknown",
                "status": "Network information unavailable"
            }

        for line in result.stdout.splitlines():
            parts = line.split(":", 2)

            if len(parts) == 3 and parts[0] == "yes":
                return {
                    "ssid": parts[1] or "Hidden network",
                    "security": parts[2] or "Open",
                    "status": "Detected"
                }

        return {
            "ssid": "Not connected",
            "security": "Unknown",
            "status": "No active Wi-Fi detected"
        }

    except (subprocess.SubprocessError, FileNotFoundError):
        return {
            "ssid": "Unavailable",
            "security": "Unknown",
            "status": "Wi-Fi detection unavailable"
        }
