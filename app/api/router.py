from fastapi import APIRouter
from app.services.router import check_router

router = APIRouter(prefix="/router", tags=["Router"])

@router.get("/status")
def router_status():
    return check_router()
