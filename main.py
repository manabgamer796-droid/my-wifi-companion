from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.core.config import APP_NAME, APP_VERSION

from app.api.router import router as router_api
from app.api.devices import router as devices_api
from app.api.wifi import router as wifi_api
from app.api.system import router as system_api
from app.api.network import router as network_api
from app.api.overview import router as overview_api
from app.api.health import router as project_health_api
from app.api.integrations import router as integrations_api
from app.api.history import router as history_api
from app.api.doctor import router as doctor_api


app = FastAPI(title=APP_NAME, version=APP_VERSION)

BASE_DIR = Path(__file__).resolve().parent

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "app" / "static"),
    name="static"
)

app.include_router(router_api)
app.include_router(devices_api)
app.include_router(wifi_api)
app.include_router(system_api)
app.include_router(network_api)
app.include_router(overview_api)
app.include_router(project_health_api)
app.include_router(integrations_api)
app.include_router(history_api)
app.include_router(doctor_api)


@app.get("/")
def home():
    return {
        "app": APP_NAME,
        "version": APP_VERSION,
        "status": "running"
    }


@app.get("/dashboard")
def dashboard():
    return FileResponse(BASE_DIR / "app" / "static" / "index.html")


@app.get("/health")
def health():
    return {"status": "online"}
