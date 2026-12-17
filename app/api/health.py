from fastapi import APIRouter

from app.services.health import get_project_health

router = APIRouter(
    prefix="/project",
    tags=["Project"]
)


@router.get("/health")
def project_health():
    health = get_project_health()

    return {
        "success": health["status"] == "healthy",
        "health": health
    }
