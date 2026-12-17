
import socket
import subprocess
import ipaddress


def get_network_route():
    try:
        result = subprocess.run(
            ["ip", "route"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False
        )

        if result.returncode != 0:
            return None, None

        gateway = None
        interface = None

        for line in result.stdout.splitlines():
            parts = line.split()

            if parts and parts[0] == "default":
                if "via" in parts:
                    gateway = parts[parts.index("via") + 1]

                if "dev" in parts:
                    interface = parts[parts.index("dev") + 1]

                break

        return gateway, interface

    except (subprocess.SubprocessError, FileNotFoundError):
        return None, None


def get_local_ip():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
            sock.connect(("192.168.1.1", 80))
            return sock.getsockname()[0]

    except OSError:
        return "Unavailable"


def check_internet():
    try:
        connection = socket.create_connection(
            ("example.com", 443),
            timeout=5
        )
        connection.close()
        return True

    except OSError:
        return False


def check_gateway(gateway):
    if not gateway:
        return False

    try:
        ipaddress.ip_address(gateway)

        with socket.create_connection(
            (gateway, 80),
            timeout=3
        ):
            return True

    except (OSError, ValueError):
        return False


def get_network_diagnostics():
    gateway, interface = get_network_route()
    local_ip = get_local_ip()
    internet_available = check_internet()
    gateway_reachable = check_gateway(gateway)

    if internet_available:
        message = "Internet connection is available"
    elif gateway_reachable:
        message = "Gateway is reachable, but internet is unavailable"
    else:
        message = "Network connectivity could not be confirmed"

    return {
        "internet_available": internet_available,
        "local_ip": local_ip,
        "gateway": gateway or "Unavailable",
        "interface": interface or "Unavailable",
        "gateway_reachable": gateway_reachable,
        "message": message
    }
