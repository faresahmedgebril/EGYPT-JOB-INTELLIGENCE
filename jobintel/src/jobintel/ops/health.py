from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any
from urllib.parse import urlparse

import structlog
from sqlalchemy import Engine, select, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from jobintel.models import Run

logger = structlog.get_logger(__name__)


def health_snapshot(
    engine: Engine,
    *,
    now: datetime | None = None,
    stale_after: timedelta = timedelta(hours=24),
) -> tuple[int, dict[str, Any]]:
    """Return the HTTP status and a safe health payload."""
    current_time = now or datetime.now(timezone.utc)
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        with Session(engine) as session:
            latest_run = session.scalar(select(Run).order_by(Run.started_at.desc()).limit(1))
    except SQLAlchemyError:
        logger.warning("health_check_failed", component="database")
        return 503, {"status": "unhealthy", "database": "unavailable", "last_run": None}

    if latest_run is None:
        return 200, {"status": "ok", "database": "ok", "last_run": None}

    reference_time = latest_run.finished_at or latest_run.started_at
    # SQLite drops timezone metadata in tests; PostgreSQL returns aware timestamps.
    if reference_time.tzinfo is None:
        reference_time = reference_time.replace(tzinfo=timezone.utc)
    if current_time.tzinfo is None:
        current_time = current_time.replace(tzinfo=timezone.utc)
    age = current_time - reference_time
    is_stale = age > stale_after
    is_failed = latest_run.status == "failed"
    is_healthy = not (is_stale or is_failed)

    payload = {
        "status": "ok" if is_healthy else "unhealthy",
        "database": "ok",
        "last_run": {
            "id": str(latest_run.id),
            "status": latest_run.status,
            "started_at": latest_run.started_at.isoformat(),
            "finished_at": latest_run.finished_at.isoformat() if latest_run.finished_at else None,
        },
    }
    return (200 if is_healthy else 503), payload


def build_handler(engine: Engine) -> type[BaseHTTPRequestHandler]:
    class HealthHandler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:  # noqa: N802 - required by BaseHTTPRequestHandler
            if urlparse(self.path).path != "/health":
                self.send_error(404)
                return
            status_code, payload = health_snapshot(engine)
            body = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
            self.send_response(status_code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, format: str, *args: Any) -> None:
            logger.info("health_http_request", message=format % args)

    return HealthHandler


def serve_health(engine: Engine, host: str = "127.0.0.1", port: int = 8000) -> None:
    server = ThreadingHTTPServer((host, port), build_handler(engine))
    logger.info("health_server_started", host=host, port=port)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        logger.info("health_server_stopping")
    finally:
        server.server_close()
