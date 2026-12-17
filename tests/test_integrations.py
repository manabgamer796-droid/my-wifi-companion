
import pytest
import requests

from unittest.mock import patch, Mock

from app.integrations.manager import get_router_adapter
from app.integrations.tplink import TPLinkAdapter


@pytest.mark.parametrize(
    "brand",
    ["tp-link", "huawei", "d-link", "netgear"]
)
def test_router_adapter_creation(brand):
    adapter = get_router_adapter(brand)
    assert adapter is not None


def test_unsupported_router():
    with pytest.raises(ValueError):
        get_router_adapter("unknown")


def test_router_brand_normalization():
    assert isinstance(get_router_adapter(" TP-LINK "), TPLinkAdapter)


def test_router_status():
    adapter = get_router_adapter("tp-link")
    status = adapter.get_status()

    assert status["brand"] == "TP-Link"
    assert status["status"] in [
        "reachable",
        "unreachable",
        "timeout",
        "error",
        "not_configured"
    ]


@patch("app.integrations.tplink.requests.get")
def test_router_timeout(mock_get):
    mock_get.side_effect = requests.Timeout

    status = TPLinkAdapter().get_status()

    assert status["status"] == "timeout"


@patch("app.integrations.tplink.requests.get")
def test_router_connection_error(mock_get):
    mock_get.side_effect = requests.ConnectionError

    status = TPLinkAdapter().get_status()

    assert status["status"] == "unreachable"


@patch("app.integrations.tplink.requests.get")
def test_router_http_response(mock_get):
    mock_response = Mock()
    mock_response.status_code = 200
    mock_get.return_value = mock_response

    status = TPLinkAdapter().get_status()

    assert status["status"] == "reachable"
    assert status["http_status"] == 200


@patch("app.integrations.tplink.requests.get")
def test_router_http_error_response(mock_get):
    mock_response = Mock()
    mock_response.status_code = 500
    mock_get.return_value = mock_response

    status = TPLinkAdapter().get_status()

    assert status["http_status"] == 500

import pytest
import requests

from unittest.mock import patch, Mock

from app.integrations.manager import get_router_adapter
from app.integrations.tplink import TPLinkAdapter


@pytest.mark.parametrize(
    "brand",
    ["tp-link", "huawei", "d-link", "netgear"]
)
def test_router_adapter_creation(brand):
    adapter = get_router_adapter(brand)
    assert adapter is not None


def test_unsupported_router():
    with pytest.raises(ValueError):
        get_router_adapter("unknown")


def test_router_brand_normalization():
    assert isinstance(get_router_adapter(" TP-LINK "), TPLinkAdapter)


def test_router_status():
    adapter = get_router_adapter("tp-link")
    status = adapter.get_status()

    assert status["brand"] == "TP-Link"
    assert status["status"] in [
        "reachable",
        "unreachable",
        "timeout",
        "error",
        "not_configured"
    ]


@patch("app.integrations.tplink.requests.get")
def test_router_timeout(mock_get):
    mock_get.side_effect = requests.Timeout

    status = TPLinkAdapter().get_status()

    assert status["status"] == "timeout"


@patch("app.integrations.tplink.requests.get")
def test_router_connection_error(mock_get):
    mock_get.side_effect = requests.ConnectionError

    status = TPLinkAdapter().get_status()

    assert status["status"] == "unreachable"


@patch("app.integrations.tplink.requests.get")
def test_router_http_response(mock_get):
    mock_response = Mock()
    mock_response.status_code = 200
    mock_get.return_value = mock_response

    status = TPLinkAdapter().get_status()

    assert status["status"] == "reachable"
    assert status["http_status"] == 200


@patch("app.integrations.tplink.requests.get")
def test_router_http_error_response(mock_get):
    mock_response = Mock()
    mock_response.status_code = 500
    mock_get.return_value = mock_response

    status = TPLinkAdapter().get_status()

    assert status["http_status"] == 500
