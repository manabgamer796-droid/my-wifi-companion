
import socket
import subprocess
import ipaddress
import time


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


def get_local_ip(gateway=None):
    targets = []

    if gateway:
        targets.append(gateway)

    targets.append("1.1.1.1")

    for target in targets:
        try:
            ipaddress.IPv4Address(target)

            with socket.socket(
                socket.AF_INET,
                socket.SOCK_DGRAM
            ) as sock:
                sock.connect((target, 53))
                local_ip = sock.getsockname()[0]

                if local_ip != "0.0.0.0":
                    return local_ip

        except (OSError, ValueError):
            continue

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


def check_dns():
    try:
        socket.getaddrinfo(
            "example.com",
            443,
            type=socket.SOCK_STREAM
        )
        return True

    except socket.gaierror:
        return False


def measure_dns_latency():
    start = time.perf_counter()

    try:
        socket.getaddrinfo(
            "example.com",
            443,
            type=socket.SOCK_STREAM
        )

        elapsed = (time.perf_counter() - start) * 1000
        return round(elapsed, 2)

    except socket.gaierror:
        return None


def measure_tcp_latency(host="example.com", port=443, timeout=5):
    try:
        addresses = socket.getaddrinfo(
            host,
            port,
            type=socket.SOCK_STREAM
        )

        if not addresses:
            return None

        address = addresses[0][4]

        start = time.perf_counter()

        connection = socket.create_connection(
            address,
            timeout=timeout
        )

        elapsed = (time.perf_counter() - start) * 1000
        connection.close()

        return round(elapsed, 2)

    except OSError:
        return None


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

    local_ip = get_local_ip(gateway)
    internet_available = check_internet()
    gateway_reachable = check_gateway(gateway)

    dns_available = check_dns()
    dns_latency_ms = measure_dns_latency()
    internet_latency_ms = measure_tcp_latency()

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
        "dns_available": dns_available,
        "dns_latency_ms": dns_latency_ms,
        "internet_latency_ms": internet_latency_ms,
        "message": message
    }
