from fastapi import APIRouter

from app.services.doctor import diagnose_network

router = APIRouter(
    prefix="/doctor",
    tags=["Smart Wi-Fi Doctor"]
)


@router.get("/diagnose")
def doctor_diagnosis():
    return diagnose_network()
