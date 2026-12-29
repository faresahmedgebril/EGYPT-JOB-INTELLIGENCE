# Egypt Job Intelligence — Python implementation (v1)

This directory contains the Python implementation defined by the SDLC v1.0 plan. It is kept separate from the repository's existing prompt/report workflow so the existing files remain unchanged.

## Baseline

- Python 3.12
- PostgreSQL (Neon in the v1 deployment plan)
- SQLAlchemy + Alembic
- Pydantic v2 configuration validation
- `httpx` for HTTP, `selectolax` for HTML parsing, `tenacity` for retries
- `structlog` JSON logging
- `pytest`, `respx`, `freezegun`, `ruff`, and `mypy`

## Local setup

1. Install Python 3.12 and [`uv`](https://docs.astral.sh/uv/).
2. Create a Neon PostgreSQL database and copy `.env.example` to `.env`.
3. Put the database connection string in `DATABASE_URL` in `.env`.
4. Install dependencies: `uv sync --all-groups`.
5. Apply the schema: `uv run alembic upgrade head`.
6. Start the health endpoint: `uv run jobintel health`.
7. Check `http://127.0.0.1:8000/health`.

Secrets are read from environment variables and must be stored in GitHub Actions Secrets for hosted runs. They must never be committed or printed in logs.

## Database

The initial Alembic migration creates the 13 tables defined in the Data Design chapter. All timestamps are stored in UTC. The application displays local time in `Africa/Cairo`.

## Health endpoint

`GET /health` checks PostgreSQL connectivity and the latest run. It returns HTTP 200 when the database is reachable and there is no known stale/failed run; it returns HTTP 503 when the database is unavailable, the latest run failed, or the latest completed run is more than 24 hours old. A fresh installation with no run history reports healthy so the M0 endpoint can be verified before the collection pipeline is built.

## Development checks

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy src/jobintel
uv run pytest --cov=jobintel --cov-report=term-missing
python scripts/check_secrets.py
```

## Current milestone

M0 establishes the package, configuration, database schema/migration, structured logging, health endpoint, tests, and CI. Collection and the remaining workflow stages are implemented in subsequent milestones from the SDLC plan.
