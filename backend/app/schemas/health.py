from __future__ import annotations

"""Health-check response schemas."""

from pydantic import BaseModel


class HealthResponse(BaseModel):
  """Status payload returned by the API health endpoint."""

  status: str
  service: str
  environment: str
  version: str
  database: str
  redis: str
  objectStorage: str
