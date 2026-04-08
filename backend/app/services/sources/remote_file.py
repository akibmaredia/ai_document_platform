from __future__ import annotations

"""Remote-file source adapter.

This module should eventually fetch or stage a remote file URL and normalize
the result into the same raw-document contract used by manual uploads.
"""

from dataclasses import dataclass

from app.services.sources.base import ImportMethod, RawDocumentAsset, SourceDescriptor, SourceType


@dataclass(slots=True)
class RemoteFileAdapter:
  """Represents a one-time pull import from a remote file location."""

  url: str
  storage_bucket: str
  storage_path: str
  owner_user_id: str | None = None
  title: str | None = None
  mime_type: str | None = None

  def prepare_asset(self) -> RawDocumentAsset:
    return RawDocumentAsset(
      storage_bucket=self.storage_bucket,
      storage_path=self.storage_path,
      source=SourceDescriptor(
        source_type=SourceType.REMOTE_FILE,
        import_method=ImportMethod.PULL,
        source_reference=self.url,
        owner_user_id=self.owner_user_id,
        filename=self.title,
        mime_type=self.mime_type,
      ),
    )
