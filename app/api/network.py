from fastapi import APIRouter

from app.services.network import get_network_diagnostics
from app.services.history import save_network_history

router = APIRouter(
    prefix="/network",
    tags=["Network"]
)


@router.get("/status")
def network_status():
    diagnostics = get_network_diagnostics()

    save_network_history(diagnostics)

    return diagnostics
