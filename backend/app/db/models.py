from __future__ import annotations

"""Model import registry for Alembic and metadata discovery.

As SQLAlchemy models are implemented, import them here so a single module load
registers the full table set with `Base.metadata`.
"""

from app.models import (  # noqa: F401
  chunk,
  citation,
  document,
  document_permission,
  document_source,
  import_job,
  ingestion_job,
  query,
  user,
)
