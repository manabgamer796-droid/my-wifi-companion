
import subprocess
import ipaddress
from typing import List

from app.services.models import Device


def get_connected_devices() -> List[Device]:
    try:
        result = subprocess.run(
            ["ip", "neigh", "show"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False
        )
    except (subprocess.SubprocessError, FileNotFoundError):
        return []

    if result.returncode != 0:
        return []

    devices = []
    seen_ips = set()

    ignored_ips = {"100.115.92.25"}

    for line in result.stdout.splitlines():
        parts = line.split()

        if len(parts) < 2:
            continue

        ip_address = parts[0]

        try:
            ipaddress.ip_address(ip_address)
        except ValueError:
            continue

        if ip_address in ignored_ips or ip_address in seen_ips:
            continue

        mac_address = None

        if "lladdr" in parts:
            index = parts.index("lladdr")

            if index + 1 < len(parts):
                mac_address = parts[index + 1]

        state = parts[-1]

        devices.append(
            Device(
                name="Unknown device",
                ip_address=ip_address,
                mac_address=mac_address,
                connected=state in {"REACHABLE", "DELAY", "PROBE"}
            )
        )

        seen_ips.add(ip_address)

    return devices
