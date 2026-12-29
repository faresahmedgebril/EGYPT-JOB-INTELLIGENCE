from __future__ import annotations

import pytest
from sqlalchemy.orm import sessionmaker

from jobintel.models import Run
from jobintel.orchestrator import finish_run, start_run


def test_run_lifecycle_is_recorded(engine) -> None:
    factory = sessionmaker(bind=engine, expire_on_commit=False)
    run_id = start_run(factory, "manual")
    finish_run(factory, run_id, status="success", stats={"collected": 0})
    with factory() as session:
        stored = session.get(Run, run_id)
        assert stored is not None
        assert stored.status == "success"
        assert stored.finished_at is not None
        assert stored.stats == {"collected": 0}


def test_run_rejects_unsupported_trigger(engine) -> None:
    factory = sessionmaker(bind=engine, expire_on_commit=False)
    with pytest.raises(ValueError, match="trigger"):
        start_run(factory, "other")
