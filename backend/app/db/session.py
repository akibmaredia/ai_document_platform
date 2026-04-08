from __future__ import annotations

from typing import Any

from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import sessionmaker

from app.core.config import get_settings

settings = get_settings()


def _connect_args(database_url: str) -> dict[str, Any]:
  if database_url.startswith("postgresql"):
    return {"connect_timeout": 1}

  return {}


engine = create_engine(
  settings.database_url,
  pool_pre_ping=True,
  future=True,
  connect_args=_connect_args(settings.database_url),
)

SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)


def check_database() -> bool:
  try:
    with engine.connect() as connection:
      connection.execute(text("SELECT 1"))
    return True
  except SQLAlchemyError:
    return False
