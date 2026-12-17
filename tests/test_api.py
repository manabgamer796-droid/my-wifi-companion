
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "online"


def test_router_status():
    assert client.get("/router/status").status_code == 200


def test_devices():
    response = client.get("/devices/")
    assert response.status_code == 200
    data = response.json()

    assert isinstance(data, dict)
    assert isinstance(data["devices"], list)
    assert data["total_detected"] == (
        data["connected"] + data["not_connected"]
    )


def test_wifi_settings():
    response = client.get("/wifi/settings")
    assert response.status_code == 200

    data = response.json()

    assert "wifi" in data
    assert "available" in data
    assert isinstance(data["available"], bool)


def test_system_info():
    assert client.get("/system/info").status_code == 200


def test_network_status():
    response = client.get("/network/status")
    assert response.status_code == 200

    data = response.json()

    assert "internet_available" in data
    assert "local_ip" in data
    assert "gateway" in data
    assert "interface" in data
    assert "gateway_reachable" in data
    assert "message" in data


def test_overview():
    assert client.get("/overview/").status_code == 200


def test_project_health():
    assert client.get("/project/health").status_code == 200


def test_tp_link_integration():
    response = client.get("/integrations/tp-link")
    assert response.status_code == 200

    data = response.json()

    assert data["brand"] == "tp-link"
    assert "status" in data
    assert "connected_devices" in data
    assert isinstance(data["connected_devices"], list)
    assert "wifi_settings" in data
    assert isinstance(data["wifi_settings"], dict)


def test_unsupported_router_integration():
    response = client.get("/integrations/unknown")
    assert response.status_code == 404
    assert "Unsupported router brand" in response.json()["detail"]


def test_network_history():
    response = client.get("/history/network")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_device_history():
    response = client.get("/history/devices")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_network_history_limit_validation():
    assert client.get("/history/network?limit=0").status_code == 422
    assert client.get("/history/network?limit=501").status_code == 422


def test_device_history_limit_validation():
    assert client.get("/history/devices?limit=0").status_code == 422
    assert client.get("/history/devices?limit=501").status_code == 422
