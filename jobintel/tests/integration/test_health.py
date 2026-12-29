from __future__ import annotations

from datetime import datetime, timedelta, timezone
from uuid import uuid4

from sqlalchemy.orm import Session

from jobintel.models import EXPECTED_TABLES, Base, Run
from jobintel.ops.health import health_snapshot


def test_initial_schema_contains_all_thirteen_tables(engine) -> None:
    assert set(Base.metadata.tables) == EXPECTED_TABLES
    assert len(Base.metadata.tables) == 13


def test_health_is_healthy_on_fresh_database(engine) -> None:
    status_code, payload = health_snapshot(engine)
    assert status_code == 200
    assert payload == {"status": "ok", "database": "ok", "last_run": None}


def test_health_fails_when_latest_run_failed(engine) -> None:
    now = datetime.now(timezone.utc)
    with Session(engine) as session:
        session.add(
            Run(
                id=uuid4(),
                started_at=now,
                finished_at=now,
                trigger="manual",
                status="failed",
                stats={},
            )
        )
        session.commit()
    status_code, payload = health_snapshot(engine, now=now)
    assert status_code == 503
    assert payload["status"] == "unhealthy"
    assert payload["last_run"]["status"] == "failed"


def test_health_fails_when_last_run_is_older_than_twenty_four_hours(engine) -> None:
    now = datetime.now(timezone.utc)
    old = now - timedelta(hours=24, seconds=1)
    with Session(engine) as session:
        session.add(
            Run(
                id=uuid4(),
                started_at=old,
                finished_at=old,
                trigger="schedule",
                status="success",
                stats={},
            )
        )
        session.commit()
    status_code, payload = health_snapshot(engine, now=now)
    assert status_code == 503
    assert payload["status"] == "unhealthy"


def test_health_http_endpoint_returns_200_on_fresh_database(engine) -> None:
    import json
    import threading
    from http.server import ThreadingHTTPServer
    from urllib.request import urlopen

    from jobintel.ops.health import build_handler

    server = ThreadingHTTPServer(("127.0.0.1", 0), build_handler(engine))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        with urlopen(f"http://127.0.0.1:{server.server_port}/health", timeout=3) as response:
            payload = json.loads(response.read().decode("utf-8"))
            assert response.status == 200
            assert payload["status"] == "ok"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=3)
