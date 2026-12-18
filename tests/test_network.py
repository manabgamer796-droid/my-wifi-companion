
from unittest.mock import patch, Mock

from app.services.network import (
    get_network_route,
    check_internet,
    check_gateway,
    check_dns,
    measure_dns_latency,
    measure_tcp_latency,
)


@patch("app.services.network.subprocess.run")
def test_get_network_route(mock_run):
    mock_run.return_value = Mock(
        returncode=0,
        stdout="default via 192.168.1.1 dev eth0\n"
    )

    gateway, interface = get_network_route()

    assert gateway == "192.168.1.1"
    assert interface == "eth0"


@patch("app.services.network.socket.create_connection")
def test_check_internet_success(mock_connection):
    mock_connection.return_value = Mock()

    assert check_internet() is True


@patch("app.services.network.socket.create_connection")
def test_check_internet_failure(mock_connection):
    mock_connection.side_effect = OSError

    assert check_internet() is False


def test_check_gateway_invalid():
    assert check_gateway("invalid-ip") is False


@patch("app.services.network.socket.create_connection")
def test_check_gateway_success(mock_connection):
    mock_connection.return_value.__enter__.return_value = Mock()

    assert check_gateway("192.168.1.1") is True


@patch("app.services.network.socket.getaddrinfo")
def test_check_dns_success(mock_dns):
    mock_dns.return_value = [(None, None, None, None, ("1.2.3.4", 443))]

    assert check_dns() is True


@patch("app.services.network.socket.getaddrinfo")
def test_check_dns_failure(mock_dns):
    import socket
    mock_dns.side_effect = socket.gaierror

    assert check_dns() is False


@patch("app.services.network.socket.getaddrinfo")
@patch("app.services.network.time.perf_counter")
def test_measure_dns_latency(mock_timer, mock_dns):
    mock_dns.return_value = [(None, None, None, None, ("1.2.3.4", 443))]
    mock_timer.side_effect = [1.0, 1.025]

    assert measure_dns_latency() == 25.0


@patch("app.services.network.socket.create_connection")
@patch("app.services.network.socket.getaddrinfo")
@patch("app.services.network.time.perf_counter")
def test_measure_tcp_latency(mock_timer, mock_dns, mock_connection):
    mock_dns.return_value = [(None, None, None, None, ("1.2.3.4", 443))]
    mock_timer.side_effect = [1.0, 1.040]
    mock_connection.return_value = Mock()

    assert measure_tcp_latency() == 40.0


@patch("app.services.network.socket.getaddrinfo")
def test_measure_tcp_latency_dns_failure(mock_dns):
    import socket
    mock_dns.side_effect = socket.gaierror

    assert measure_tcp_latency() is None
