from __future__ import annotations

"""Shared FastAPI dependencies.

This module should become the home for request-scoped dependencies such as:
- database session lifecycle management
- authenticated user resolution
- request metadata extraction
- permission checks shared across route handlers
"""

from collections.abc import Generator

from sqlalchemy.orm import Session

from app.db.session import SessionLocal


def get_db_session() -> Generator[Session, None, None]:
  """Yield a SQLAlchemy session for route handlers and close it after use."""
  session = SessionLocal()
  try:
    yield session
  finally:
    session.close()
