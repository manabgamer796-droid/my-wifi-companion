from pydantic import BaseModel
from typing import Optional


class RouterStatus(BaseModel):
    connected: bool
    router_ip: Optional[str] = None
    message: str


class Device(BaseModel):
    name: str
    ip_address: str
    mac_address: Optional[str] = None
    connected: bool = True


class WifiSettings(BaseModel):
    ssid: str
    security: str
