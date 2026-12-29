from __future__ import annotations

import pytest
from pydantic import ValidationError

from jobintel.config import Settings


def test_settings_load_required_database_url() -> None:
    settings = Settings.from_env({"DATABASE_URL": "sqlite+pysqlite:///:memory:"})
    assert settings.database_url.get_secret_value() == "sqlite+pysqlite:///:memory:"
    assert settings.log_level == "INFO"
    assert settings.app_timezone == "Africa/Cairo"
    assert settings.health_port == 8000


def test_settings_reject_missing_database_url() -> None:
    with pytest.raises(ValueError, match="DATABASE_URL"):
        Settings.from_env({})


def test_settings_reject_invalid_log_level() -> None:
    with pytest.raises(ValidationError, match="LOG_LEVEL"):
        Settings.from_env({"DATABASE_URL": "sqlite://", "LOG_LEVEL": "TRACE"})


def test_settings_reject_invalid_port() -> None:
    with pytest.raises(ValidationError):
        Settings.from_env({"DATABASE_URL": "sqlite://", "HEALTH_PORT": "70000"})
