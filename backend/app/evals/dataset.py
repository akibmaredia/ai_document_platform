from __future__ import annotations

"""Evaluation dataset shapes.

This module should contain the canonical case format for retrieval and answer
evaluation runs against a known document set.
"""

from dataclasses import dataclass, field


@dataclass(slots=True)
class EvalCase:
  """Single evaluation scenario for the RAG system."""

  question: str
  expected_document_ids: list[str] = field(default_factory=list)
  expected_answer_notes: str | None = None
  is_unanswerable: bool = False
