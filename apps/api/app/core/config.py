from __future__ import annotations

import os
from pydantic import BaseModel


def _normalize_db_url(url: str) -> str:
    """Route any Postgres URL (e.g. Render's postgres:// / postgresql://) to the psycopg v3 driver."""
    url = url.strip()
    for prefix in ("postgres://", "postgresql://", "postgresql+psycopg2://"):
        if url.startswith(prefix):
            return "postgresql+psycopg://" + url[len(prefix):]
    return url


class Settings(BaseModel):
    PROJECT_NAME: str = "API Contract Studio"
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = os.getenv("SECRET_KEY", "dev-insecure-secret-key-change-in-production-32bytes-min")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 24 hours
    DATABASE_URL: str = _normalize_db_url(os.getenv("DATABASE_URL", "sqlite:///./contract_studio.db"))
    # Comma-separated list, e.g. "https://api-contract-sandy.vercel.app,http://localhost:3000"
    CORS_ORIGINS: list[str] = [
        o.strip().rstrip("/")
        for o in os.getenv(
            "CORS_ORIGINS",
            "http://localhost:3000,http://127.0.0.1:3000,http://localhost:8000",
        ).split(",")
        if o.strip()
    ]


settings = Settings()
