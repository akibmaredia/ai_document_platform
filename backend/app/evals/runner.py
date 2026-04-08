from __future__ import annotations

"""Evaluation runner placeholders.

This module should eventually orchestrate dataset execution, metric collection,
and human-readable reporting for retrieval and answer-quality checks.
"""

from dataclasses import dataclass, field

from app.evals.dataset import EvalCase


@dataclass(slots=True)
class EvalResult:
  """Outcome of a single evaluation case."""

  case: EvalCase
  retrieval_hit: bool = False
  citation_count: int = 0
  notes: list[str] = field(default_factory=list)


@dataclass(slots=True)
class EvalReport:
  """Aggregated evaluation output for a full run."""

  total_cases: int
  passed_cases: int
  results: list[EvalResult] = field(default_factory=list)
