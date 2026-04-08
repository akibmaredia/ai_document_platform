from __future__ import annotations

from time import sleep


def ping_task(label: str = "worker") -> dict[str, str]:
  sleep(0.1)
  return {
    "status": "completed",
    "label": label,
  }
