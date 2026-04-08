from __future__ import annotations

"""Shared retrieval and answer-generation contracts."""

from dataclasses import dataclass, field


@dataclass(slots=True)
class RetrievedChunk:
  """Retrieval candidate selected for answering."""

  chunk_id: str
  document_id: str
  text: str
  score: float
  metadata: dict[str, str] = field(default_factory=dict)


@dataclass(slots=True)
class RetrievalContext:
  """Question plus the retrieved evidence set passed to answer generation."""

  question: str
  chunks: list[RetrievedChunk]


@dataclass(slots=True)
class GeneratedAnswer:
  """Structured answer payload before it is mapped into API schemas."""

  answer: str
  citations: list[RetrievedChunk] = field(default_factory=list)
  status: str = "placeholder"
