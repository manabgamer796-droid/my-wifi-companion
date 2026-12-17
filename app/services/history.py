from app.database.connection import SessionLocal
from app.database.models import NetworkHistory, DeviceHistory


def save_network_history(data):
    db = SessionLocal()

    try:
        record = NetworkHistory(
            internet_available=data.get("internet_available", False),
            local_ip=data.get("local_ip", "Unknown"),
            gateway=data.get("gateway", "Unknown"),
            interface=data.get("interface", "Unknown"),
            message=data.get("message", "")
        )

        db.add(record)
        db.commit()
        db.refresh(record)

        return record.id

    finally:
        db.close()


def save_device_history(devices):
    db = SessionLocal()

    try:
        records = []

        for device in devices:
            records.append(
                DeviceHistory(
                    name=device.get("name", "Unknown"),
                    ip_address=device.get("ip_address", "Unknown"),
                    mac_address=device.get("mac_address"),
                    connected=device.get("connected", True)
                )
            )

        db.add_all(records)
        db.commit()

        return len(records)

    finally:
        db.close()
