from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

import app.services.outages as outages
from app.database.connection import Base
from app.database.models import OutageHistory


def setup_test_database(monkeypatch):
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )

    Base.metadata.create_all(bind=engine)

    TestSession = sessionmaker(
        bind=engine,
        autocommit=False,
        autoflush=False
    )

    monkeypatch.setattr(outages, "SessionLocal", TestSession)

    return TestSession


def test_stable_connection(monkeypatch):
    TestSession = setup_test_database(monkeypatch)

    result = outages.update_outage_status(True)

    assert result["event"] == "stable"

    db = TestSession()
    try:
        assert db.scalars(
            select(OutageHistory)
        ).all() == []
    finally:
        db.close()


def test_outage_starts(monkeypatch):
    TestSession = setup_test_database(monkeypatch)

    result = outages.update_outage_status(False)

    assert result["event"] == "outage_started"

    db = TestSession()
    try:
        records = db.scalars(
            select(OutageHistory)
        ).all()

        assert len(records) == 1
        assert records[0].resolved is False
    finally:
        db.close()


def test_ongoing_outage_is_not_duplicated(monkeypatch):
    TestSession = setup_test_database(monkeypatch)

    outages.update_outage_status(False)
    result = outages.update_outage_status(False)

    assert result["event"] == "outage_ongoing"

    db = TestSession()
    try:
        records = db.scalars(
            select(OutageHistory)
        ).all()

        assert len(records) == 1
    finally:
        db.close()


def test_outage_recovery(monkeypatch):
    TestSession = setup_test_database(monkeypatch)

    outages.update_outage_status(False)
    result = outages.update_outage_status(True)

    assert result["event"] == "recovered"
    assert result["duration_seconds"] >= 0

    db = TestSession()
    try:
        record = db.scalar(
            select(OutageHistory)
        )

        assert record.resolved is True
        assert record.recovered_at is not None
        assert record.duration_seconds >= 0
    finally:
        db.close()
