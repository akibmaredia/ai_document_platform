from __future__ import annotations

"""Security-related placeholders.

This module should eventually contain password hashing, token creation, and
authenticated-user parsing helpers. It exists now so auth logic has a stable
home as the scaffold matures into a real system.
"""


def build_dev_access_token(subject: str) -> str:
  """Return a deterministic development token for the current scaffold stage."""
  return f"dev-{subject.replace('@', '_at_')}"
