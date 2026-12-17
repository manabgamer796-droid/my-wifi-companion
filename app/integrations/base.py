
from abc import ABC, abstractmethod
from typing import Any


class RouterAdapter(ABC):

    @abstractmethod
    def get_status(self) -> dict[str, Any]:
        """Return router connection status."""
        pass

    @abstractmethod
    def get_connected_devices(self) -> list[dict[str, Any]]:
        """Return detected connected devices."""
        pass

    @abstractmethod
    def get_wifi_settings(self) -> dict[str, Any]:
        """Return available Wi-Fi settings."""
        pass

