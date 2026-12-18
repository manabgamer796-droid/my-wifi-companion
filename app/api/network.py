from fastapi import APIRouter

from app.services.network import get_network_diagnostics
from app.services.history import save_network_history
from app.services.outages import update_outage_status

router = APIRouter(
    prefix="/network",
    tags=["Network"]
)


@router.get("/status")
def network_status():
    diagnostics = get_network_diagnostics()

    save_network_history(diagnostics)

    outage = update_outage_status(
        diagnostics.get("internet_available", False)
    )

    diagnostics["outage"] = outage

    return diagnostics
