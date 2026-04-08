from __future__ import annotations

from enum import Enum

from pydantic import AnyHttpUrl, BaseModel, Field


class DocumentStatus(str, Enum):
  pending_ingestion = "pending_ingestion"
  ready = "ready"


class DocumentSummary(BaseModel):
  id: str
  title: str
  source_type: str
  status: DocumentStatus


class ImportDocumentRequest(BaseModel):
  url: AnyHttpUrl
  title: str | None = None
  source_label: str = Field(default="manual-import")
