from pathlib import Path


def get_wifi_settings():
    interfaces = Path("/sys/class/net")

    if interfaces.exists():
        names = {item.name for item in interfaces.iterdir()}

        if not any(name.startswith(("wlan", "wlp", "wl")) for name in names):
            return {
                "ssid": "Unavailable",
                "security": "Unknown",
                "status": "Wi-Fi adapter not exposed to Linux container"
            }

    return {
        "ssid": "Unavailable",
        "security": "Unknown",
        "status": "Wi-Fi detection requires host access"
    }
