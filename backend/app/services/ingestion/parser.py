from __future__ import annotations

"""Document parsing contracts.

Concrete implementations in this module should handle file-type specific text
extraction such as Markdown, plain text, and PDF parsing.
"""

from typing import Protocol

from app.services.ingestion.contracts import ParsedDocument
from app.services.sources.base import RawDocumentAsset


class DocumentParser(Protocol):
  """Protocol for source-format specific parsers."""

  def parse(self, asset: RawDocumentAsset) -> ParsedDocument:
    """Extract normalized text and metadata from a raw document asset."""

