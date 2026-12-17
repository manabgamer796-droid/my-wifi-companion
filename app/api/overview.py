from fastapi import APIRouter

router = APIRouter(prefix="/overview", tags=["Overview"])

@router.get("/")
def overview():
    return {
        "application": "My WiFi Companion",
        "modules": [
            "Router Status",
            "Connected Devices",
            "WiFi Settings",
            "System Information",
            "Network Diagnostics"
        ],
        "status": "operational"
    }
