from __future__ import annotations

import os
from collections.abc import Mapping
from functools import lru_cache

from pydantic import BaseModel, ConfigDict, Field, SecretStr, field_validator


class Settings(BaseModel):
    """Validated application settings loaded from environment variables."""

    model_config = ConfigDict(extra="forbid")

    database_url: SecretStr
    log_level: str = "INFO"
    app_timezone: str = "Africa/Cairo"
    health_host: str = "127.0.0.1"
    health_port: int = Field(default=8000, ge=1, le=65535)

    @field_validator("log_level")
    @classmethod
    def validate_log_level(cls, value: str) -> str:
        normalized = value.upper()
        if normalized not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
            raise ValueError("LOG_LEVEL must be DEBUG, INFO, WARNING, ERROR, or CRITICAL")
        return normalized

    @field_validator("app_timezone")
    @classmethod
    def validate_timezone(cls, value: str) -> str:
        from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

        try:
            ZoneInfo(value)
        except ZoneInfoNotFoundError as exc:
            raise ValueError(f"Unknown APP_TIMEZONE: {value}") from exc
        return value

    @classmethod
    def from_env(cls, environ: Mapping[str, str] | None = None) -> Settings:
        source = os.environ if environ is None else environ
        database_url = source.get("DATABASE_URL", "").strip()
        if not database_url:
            raise ValueError("Missing required setting DATABASE_URL")
        return cls(
            database_url=SecretStr(database_url),
            log_level=source.get("LOG_LEVEL", "INFO"),
            app_timezone=source.get("APP_TIMEZONE", "Africa/Cairo"),
            health_host=source.get("HEALTH_HOST", "127.0.0.1"),
            health_port=int(source.get("HEALTH_PORT", "8000")),
        )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings.from_env()
