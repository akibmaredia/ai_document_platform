from __future__ import annotations

"""Manual-upload source adapter.

This module should eventually contain the code that transforms browser uploads
into canonical raw-document assets persisted in object storage.
"""

from dataclasses import dataclass

from app.services.sources.base import ImportMethod, RawDocumentAsset, SourceDescriptor, SourceType


@dataclass(slots=True)
class ManualUploadAdapter:
  """Transforms a validated upload request into a source descriptor."""

  filename: str
  storage_bucket: str
  storage_path: str
  mime_type: str | None = None
  owner_user_id: str | None = None

  def prepare_asset(self) -> RawDocumentAsset:
    return RawDocumentAsset(
      storage_bucket=self.storage_bucket,
      storage_path=self.storage_path,
      source=SourceDescriptor(
        source_type=SourceType.MANUAL_UPLOAD,
        import_method=ImportMethod.PUSH,
        source_reference=self.filename,
        owner_user_id=self.owner_user_id,
        filename=self.filename,
        mime_type=self.mime_type,
      ),
    )
