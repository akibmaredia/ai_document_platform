from __future__ import annotations

"""Shared contracts for the ingestion pipeline.

These dataclasses provide the handoff shapes between parsing, chunking,
embedding, and persistence without forcing the full implementation yet.
"""

from dataclasses import dataclass, field


@dataclass(slots=True)
class ParsedDocument:
  """Normalized document text produced by the parser stage."""

  text: str
  title: str | None = None
  source_path: str | None = None
  metadata: dict[str, str] = field(default_factory=dict)


@dataclass(slots=True)
class ChunkingConfig:
  """Runtime knobs for chunk sizing and overlap."""

  target_tokens: int = 600
  overlap_tokens: int = 80


@dataclass(slots=True)
class TextChunk:
  """Chunk of normalized document text ready for embedding and storage."""

  chunk_index: int
  text: str
  token_count: int
  metadata: dict[str, str] = field(default_factory=dict)


@dataclass(slots=True)
class EmbeddedChunk:
  """Chunk paired with a provider/model identifier and vector payload."""

  chunk: TextChunk
  vector: list[float]
  embedding_model: str
