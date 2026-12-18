from datetime import timezone

from fastapi import APIRouter, Query
from sqlalchemy import select, desc

from app.database.connection import SessionLocal
from app.database.models import (
    NetworkHistory,
    DeviceHistory,
    OutageHistory
)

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
                "id": r.id,
                "internet_available": r.internet_available,
                "local_ip": r.local_ip,
                "gateway": r.gateway,
                "interface": r.interface,
                "message": r.message,
                "recorded_at": r.recorded_at.isoformat()
            }
            for r in records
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
                "id": r.id,
                "name": r.name,
                "ip_address": r.ip_address,
                "mac_address": r.mac_address,
                "connected": r.connected,
                "recorded_at": r.recorded_at.isoformat()
            }
            for r in records
        ]
    finally:
        db.close()


@router.get("/outages")
def outage_history(limit: int = Query(50, ge=1, le=500)):
    db = SessionLocal()

    try:
        records = db.scalars(
            select(OutageHistory)
            .order_by(desc(OutageHistory.id))
            .limit(limit)
        ).all()

        return [
            {
                "id": r.id,
                "started_at": r.started_at.isoformat(),
                "recovered_at": (
                    r.recovered_at.isoformat()
                    if r.recovered_at else None
                ),
                "duration_seconds": r.duration_seconds,
                "resolved": r.resolved,
                "status": (
                    "Recovered" if r.resolved else "Ongoing"
                )
            }
            for r in records
        ]
    finally:
        db.close()

@router.get("/stability")
def network_stability():
    db = SessionLocal()

    try:
        records = db.scalars(select(NetworkHistory)).all()

        total = len(records)
        successful = sum(1 for r in records if r.internet_available)
        failed = total - successful

        uptime = round((successful / total) * 100, 2) if total else None

        if total == 0:
            rating = "No data"
        elif uptime >= 99:
            rating = "Excellent"
        elif uptime >= 95:
            rating = "Good"
        elif uptime >= 80:
            rating = "Fair"
        else:
            rating = "Poor"

        return {
            "total_checks": total,
            "successful_checks": successful,
            "failed_checks": failed,
            "uptime_percentage": uptime,
            "stability_rating": rating
        }
    finally:
        db.close()

