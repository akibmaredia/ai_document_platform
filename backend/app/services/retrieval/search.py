from __future__ import annotations

"""Retrieval service contracts.

Concrete implementations should hide vector search details, permission filters,
and future hybrid-retrieval behavior behind a small interface.
"""

from typing import Protocol

from app.services.retrieval.contracts import RetrievedChunk


class RetrievalService(Protocol):
  """Protocol for turning a question into ranked chunk candidates."""

  def retrieve(self, question: str, document_ids: list[str], limit: int = 5) -> list[RetrievedChunk]:
    """Return ranked chunks eligible for answer generation."""

