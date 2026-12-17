
from unittest.mock import patch, Mock

from app.services.devices import get_connected_devices


@patch("app.services.devices.subprocess.run")
def test_detect_reachable_device(mock_run):
    mock_run.return_value = Mock(
        returncode=0,
        stdout="192.168.1.10 dev eth0 lladdr aa:bb:cc:dd:ee:ff REACHABLE\n"
    )

    devices = get_connected_devices()

    assert len(devices) == 1
    assert devices[0].ip_address == "192.168.1.10"
    assert devices[0].mac_address == "aa:bb:cc:dd:ee:ff"
    assert devices[0].connected is True


@patch("app.services.devices.subprocess.run")
def test_ignore_virtual_gateway(mock_run):
    mock_run.return_value = Mock(
        returncode=0,
        stdout="100.115.92.25 dev eth0 REACHABLE\n"
    )

    devices = get_connected_devices()

    assert devices == []


@patch("app.services.devices.subprocess.run")
def test_invalid_ip_is_ignored(mock_run):
    mock_run.return_value = Mock(
        returncode=0,
        stdout="invalid-ip dev eth0 REACHABLE\n"
    )

    devices = get_connected_devices()

    assert devices == []


@patch("app.services.devices.subprocess.run")
def test_stale_device_is_not_connected(mock_run):
    mock_run.return_value = Mock(
        returncode=0,
        stdout="192.168.1.20 dev eth0 lladdr aa:bb:cc:dd:ee:11 STALE\n"
    )

    devices = get_connected_devices()

    assert len(devices) == 1
    assert devices[0].connected is False


@patch("app.services.devices.subprocess.run")
def test_command_failure(mock_run):
    mock_run.return_value = Mock(
        returncode=1,
        stdout=""
    )

    devices = get_connected_devices()

    assert devices == []
