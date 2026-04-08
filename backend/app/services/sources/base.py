from __future__ import annotations

"""Contracts for document source adapters.

Source adapters are responsible for normalizing source-specific input into the
canonical raw-document contract consumed by the ingestion pipeline.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Protocol


class SourceType(str, Enum):
  MANUAL_UPLOAD = "manual_upload"
  REMOTE_FILE = "remote_file"
  S3_OBJECT = "s3_object"


class ImportMethod(str, Enum):
  PUSH = "push"
  PULL = "pull"


@dataclass(slots=True)
class SourceDescriptor:
  """Normalized metadata describing where a document originated."""

  source_type: SourceType
  import_method: ImportMethod
  source_reference: str
  owner_user_id: str | None = None
  filename: str | None = None
  mime_type: str | None = None
  metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class RawDocumentAsset:
  """Canonical input handed to the ingestion pipeline after source intake."""

  storage_bucket: str
  storage_path: str
  source: SourceDescriptor
  checksum: str | None = None


class SourceAdapter(Protocol):
  """Protocol implemented by each source-specific adapter."""

  def prepare_asset(self) -> RawDocumentAsset:
    """Validate source input and return the canonical raw-document asset."""

