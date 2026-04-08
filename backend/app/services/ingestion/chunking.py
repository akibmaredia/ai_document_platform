from __future__ import annotations

"""Chunking contracts and placeholder utilities.

This module should evolve into the home for chunk-size heuristics, overlap
logic, and structure-aware splitting strategies.
"""

from typing import Protocol

from app.services.ingestion.contracts import ChunkingConfig, ParsedDocument, TextChunk


class TextChunker(Protocol):
  """Protocol for converting parsed text into ordered retrieval chunks."""

  def chunk(self, document: ParsedDocument, config: ChunkingConfig) -> list[TextChunk]:
    """Split a parsed document into chunks with stable ordering and metadata."""

