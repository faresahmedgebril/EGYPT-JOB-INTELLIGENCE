from __future__ import annotations

import sys

from sqlalchemy import create_engine, inspect

from jobintel.config import Settings
from jobintel.models import EXPECTED_TABLES


def main() -> int:
    settings = Settings.from_env()
    engine = create_engine(settings.database_url.get_secret_value(), pool_pre_ping=True)
    try:
        actual = set(inspect(engine).get_table_names()) - {"alembic_version"}
        missing = EXPECTED_TABLES - actual
        unexpected = actual - EXPECTED_TABLES
        if missing or unexpected:
            print(
                f"Schema mismatch. Missing: {sorted(missing)}; unexpected: {sorted(unexpected)}",
                file=sys.stderr,
            )
            return 1
        print(f"Schema verified: {len(actual)} application tables")
        return 0
    finally:
        engine.dispose()


if __name__ == "__main__":
    raise SystemExit(main())
