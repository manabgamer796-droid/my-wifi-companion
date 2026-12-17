import requests

from app.core.config import ROUTER_IP


def check_router():
    if not ROUTER_IP:
        return {
            "connected": False,
            "authenticated": False,
            "http_status": None,
            "message": "Router IP not configured"
        }

    try:
        response = requests.get(
            f"http://{ROUTER_IP}",
            timeout=5,
            allow_redirects=True
        )

        return {
            "connected": True,
            "authenticated": False,
            "http_status": response.status_code,
            "message": "Router web interface is reachable. Authentication has not been verified."
        }

    except requests.Timeout:
        return {
            "connected": False,
            "authenticated": False,
            "http_status": None,
            "message": "Router connection timed out"
        }

    except requests.ConnectionError:
        return {
            "connected": False,
            "authenticated": False,
            "http_status": None,
            "message": "Router connection failed"
        }

    except requests.RequestException:
        return {
            "connected": False,
            "authenticated": False,
            "http_status": None,
            "message": "Router request failed"
        }
