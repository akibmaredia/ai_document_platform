from __future__ import annotations

"""Embedding service contracts.

The concrete implementation should live behind a provider abstraction so model
or vendor changes do not leak across the ingestion pipeline.
"""

from typing import Protocol

from app.services.ingestion.contracts import EmbeddedChunk, TextChunk


class EmbeddingsProvider(Protocol):
  """Protocol for producing embeddings for chunks of text."""

  provider_name: str
  model_name: str

  def embed_chunks(self, chunks: list[TextChunk]) -> list[EmbeddedChunk]:
    """Return embedded chunks in the same order as the input."""

