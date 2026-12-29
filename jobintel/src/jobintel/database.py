from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager

from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session, sessionmaker

from jobintel.config import Settings


def create_db_engine(settings: Settings) -> Engine:
    """Create the SQLAlchemy engine without exposing credentials in logs."""
    url = settings.database_url.get_secret_value()
    connect_args = {"connect_timeout": 10} if url.startswith("postgresql+") else {}
    return create_engine(url, pool_pre_ping=True, future=True, connect_args=connect_args)


def create_session_factory(engine: Engine) -> sessionmaker[Session]:
    return sessionmaker(bind=engine, autoflush=False, autocommit=False, expire_on_commit=False)


@contextmanager
def session_scope(factory: sessionmaker[Session]) -> Iterator[Session]:
    session = factory()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
