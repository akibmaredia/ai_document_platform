from __future__ import annotations

"""Answer-generation contracts.

The concrete implementation should call the configured chat/completions
provider and map the result into a grounded answer structure.
"""

from typing import Protocol

from app.services.retrieval.contracts import GeneratedAnswer, RetrievalContext


class AnswerGenerationService(Protocol):
  """Protocol for grounded answer synthesis from retrieved context."""

  def generate_answer(self, context: RetrievalContext) -> GeneratedAnswer:
    """Produce an answer and its citation set from retrieved evidence."""

