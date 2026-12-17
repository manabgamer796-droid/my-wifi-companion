from app.integrations.tplink import TPLinkAdapter
from app.integrations.huawei import HuaweiAdapter
from app.integrations.dlink import DLinkAdapter
from app.integrations.netgear import NetgearAdapter


ROUTER_ADAPTERS = {
    "tp-link": TPLinkAdapter,
    "huawei": HuaweiAdapter,
    "d-link": DLinkAdapter,
    "netgear": NetgearAdapter,
}


def get_router_adapter(brand: str):
    if not isinstance(brand, str):
        raise ValueError("Router brand must be a string")

    normalized_brand = brand.strip().lower()
    adapter_class = ROUTER_ADAPTERS.get(normalized_brand)

    if adapter_class is None:
        raise ValueError(f"Unsupported router brand: {brand}")

    return adapter_class()
