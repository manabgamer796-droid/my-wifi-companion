from datetime import datetime, timezone

from sqlalchemy import (
    Boolean,
    DateTime,
    Integer,
    String
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database.connection import Base


class NetworkHistory(Base):
    __tablename__ = "network_history"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    internet_available: Mapped[bool] = mapped_column(Boolean)
    local_ip: Mapped[str] = mapped_column(String(45))
    gateway: Mapped[str] = mapped_column(String(45))
    interface: Mapped[str] = mapped_column(String(50))
    message: Mapped[str] = mapped_column(String(255))

    recorded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )


class DeviceHistory(Base):
    __tablename__ = "device_history"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    name: Mapped[str] = mapped_column(String(100))
    ip_address: Mapped[str] = mapped_column(String(45))
    mac_address: Mapped[str | None] = mapped_column(
        String(17),
        nullable=True
    )
    connected: Mapped[bool] = mapped_column(Boolean)

    recorded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )


class OutageHistory(Base):
    __tablename__ = "outage_history"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    started_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

    recovered_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    duration_seconds: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    resolved: Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )
