from __future__ import annotations

"""Ingestion pipeline orchestration.

The implementation in this module should coordinate:
- source asset intake handoff
- parsing
- chunking
- embedding generation
- chunk persistence and status updates
"""

from dataclasses import dataclass

from app.services.ingestion.chunking import TextChunker
from app.services.ingestion.embeddings import EmbeddingsProvider
from app.services.ingestion.parser import DocumentParser
from app.services.sources.base import RawDocumentAsset


@dataclass(slots=True)
class IngestionPipeline:
  """Coordinates the core ingestion stages for a normalized raw asset."""

  parser: DocumentParser
  chunker: TextChunker
  embeddings_provider: EmbeddingsProvider

  def ingest(self, asset: RawDocumentAsset) -> None:
    """Run the high-level ingestion flow for a raw document asset."""
    parsed_document = self.parser.parse(asset)
    chunks = self.chunker.chunk(parsed_document, config=self.default_chunking_config())
    self.embeddings_provider.embed_chunks(chunks)

  @staticmethod
  def default_chunking_config() -> "ChunkingConfig":
    from app.services.ingestion.contracts import ChunkingConfig

    return ChunkingConfig()
