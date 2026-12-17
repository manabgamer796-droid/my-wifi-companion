import requests
from app.core.config import ROUTER_IP

def check_router():
    if not ROUTER_IP:
        return {
            "connected": False,
            "message": "Router IP not configured"
        }

    try:
        response = requests.get(
            f"http://{ROUTER_IP}",
            timeout=5
        )
        return {
            "connected": True,
            "message": f"Router responded with status {response.status_code}"
        }
    except requests.RequestException:
        return {
            "connected": False,
            "message": "Router could not be reached"
        }
