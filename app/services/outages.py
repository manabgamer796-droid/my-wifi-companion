from datetime import datetime, timezone

from sqlalchemy import select

from app.database.connection import SessionLocal
from app.database.models import OutageHistory


def update_outage_status(internet_available: bool):
    db = SessionLocal()

    try:
        active_outage = db.scalar(
            select(OutageHistory)
            .where(OutageHistory.resolved == False)
            .order_by(OutageHistory.id.desc())
            .limit(1)
        )

        now = datetime.now(timezone.utc)

        if not internet_available:
            if active_outage is None:
                outage = OutageHistory(
                    started_at=now,
                    resolved=False
                )

                db.add(outage)
                db.commit()

                return {
                    "event": "outage_started",
                    "message": "Internet outage detected."
                }

            return {
                "event": "outage_ongoing",
                "message": "Internet is still unavailable."
            }

        if active_outage is not None:
            started_at = active_outage.started_at

            if started_at.tzinfo is None:
                started_at = started_at.replace(
                    tzinfo=timezone.utc
                )

            duration = int((now - started_at).total_seconds())

            active_outage.recovered_at = now
            active_outage.duration_seconds = max(0, duration)
            active_outage.resolved = True

            db.commit()

            return {
                "event": "recovered",
                "message": "Internet connection recovered.",
                "duration_seconds": max(0, duration)
            }

        return {
            "event": "stable",
            "message": "Internet connection is available."
        }

    finally:
        db.close()
