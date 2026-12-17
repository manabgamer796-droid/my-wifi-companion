from fastapi import APIRouter, Query
from sqlalchemy import select, desc

from app.database.connection import SessionLocal
from app.database.models import NetworkHistory, DeviceHistory

router = APIRouter(
    prefix="/history",
    tags=["History"]
)


@router.get("/network")
def network_history(limit: int = Query(50, ge=1, le=500)):
    db = SessionLocal()

    try:
        records = db.scalars(
            select(NetworkHistory)
            .order_by(desc(NetworkHistory.id))
            .limit(limit)
        ).all()

        return [
            {
                "id": record.id,
                "internet_available": record.internet_available,
                "local_ip": record.local_ip,
                "gateway": record.gateway,
                "interface": record.interface,
                "message": record.message,
                "recorded_at": record.recorded_at.isoformat()
            }
            for record in records
        ]

    finally:
        db.close()


@router.get("/devices")
def device_history(limit: int = Query(50, ge=1, le=500)):
    db = SessionLocal()

    try:
        records = db.scalars(
            select(DeviceHistory)
            .order_by(desc(DeviceHistory.id))
            .limit(limit)
        ).all()

        return [
            {
                "id": record.id,
                "name": record.name,
                "ip_address": record.ip_address,
                "mac_address": record.mac_address,
                "connected": record.connected,
                "recorded_at": record.recorded_at.isoformat()
            }
            for record in records
        ]

    finally:
        db.close()
