from __future__ import annotations

"""Shared SQLAlchemy declarative base.

This file should remain the single metadata source for ORM models so Alembic
autogeneration and model imports converge on one canonical import path.
"""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
  """Base class for all future SQLAlchemy ORM models."""

