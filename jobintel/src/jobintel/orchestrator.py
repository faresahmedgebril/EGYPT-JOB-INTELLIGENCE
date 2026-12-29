from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
from uuid import UUID, uuid4

import structlog
from sqlalchemy.orm import Session, sessionmaker

from jobintel.models import Run

logger = structlog.get_logger(__name__)


def start_run(factory: sessionmaker[Session], trigger: str) -> UUID:
    if trigger not in {"schedule", "manual", "retry"}:
        raise ValueError("trigger must be schedule, manual, or retry")
    run_id = uuid4()
    with factory.begin() as session:
        session.add(
            Run(
                id=run_id,
                started_at=datetime.now(timezone.utc),
                trigger=trigger,
                status="running",
                stats={},
            )
        )
    logger.info("run_started", run_id=str(run_id), trigger=trigger)
    return run_id


def finish_run(
    factory: sessionmaker[Session],
    run_id: UUID,
    *,
    status: str,
    stats: dict[str, Any],
    error_summary: str | None = None,
) -> None:
    if status not in {"success", "degraded", "failed"}:
        raise ValueError("status must be success, degraded, or failed")
    with factory.begin() as session:
        run = session.get(Run, run_id)
        if run is None:
            raise LookupError(f"Unknown run_id: {run_id}")
        if run.status != "running":
            raise ValueError(f"Run {run_id} is already closed")
        run.finished_at = datetime.now(timezone.utc)
        run.status = status
        run.stats = stats
        run.error_summary = error_summary
    logger.info("run_finished", run_id=str(run_id), status=status, stats=stats)
