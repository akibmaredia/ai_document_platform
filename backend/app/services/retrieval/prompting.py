from __future__ import annotations

"""Prompt assembly helpers for grounded answering.

This module should become the single place where retrieved context is converted
into model-ready instructions and context blocks.
"""

from app.services.retrieval.contracts import RetrievalContext


def build_grounded_prompt(context: RetrievalContext) -> str:
  """Create a conservative answer prompt from retrieved evidence."""
  snippets = "\n\n".join(chunk.text for chunk in context.chunks)
  return (
    "Answer the user's question using only the provided context. "
    "If the evidence is insufficient, say so.\n\n"
    f"Question:\n{context.question}\n\n"
    f"Context:\n{snippets}"
  )
