
from fastapi import APIRouter

from app.services.system import get_system_info

router = APIRouter(
    prefix="/system",
    tags=["System"]
)


@router.get("/info")
def system_info():
    info = get_system_info()

    return {
        "status": "available",
        "system": info
    }
