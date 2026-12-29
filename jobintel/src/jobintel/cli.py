from __future__ import annotations

import argparse
import sys

from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from jobintel.config import Settings
from jobintel.database import create_db_engine
from jobintel.logging_config import configure_logging
from jobintel.ops.health import serve_health


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="jobintel", description="Egypt Job Intelligence")
    subparsers = parser.add_subparsers(dest="command", required=True)

    health_parser = subparsers.add_parser("health", help="Start the /health HTTP endpoint")
    health_parser.add_argument("--host", default=None)
    health_parser.add_argument("--port", type=int, default=None)

    subparsers.add_parser("db-check", help="Verify the configured PostgreSQL connection")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        settings = Settings.from_env()
    except Exception as exc:
        print(f"Configuration error: {exc}", file=sys.stderr)
        return 2

    configure_logging(settings.log_level)
    engine = create_db_engine(settings)
    try:
        if args.command == "db-check":
            with engine.connect() as connection:
                connection.execute(text("SELECT 1"))
            print("Database connection: OK")
            return 0
        if args.command == "health":
            serve_health(
                engine,
                host=args.host or settings.health_host,
                port=args.port or settings.health_port,
            )
            return 0
    except SQLAlchemyError:
        print(
            "Database check failed. Verify DATABASE_URL and database availability.",
            file=sys.stderr,
        )
        return 1
    finally:
        if args.command == "db-check":
            engine.dispose()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
