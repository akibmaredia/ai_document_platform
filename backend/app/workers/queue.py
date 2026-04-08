from __future__ import annotations

from redis import Redis
from rq import Queue

from app.core.config import get_settings


def get_redis_connection() -> Redis:
  settings = get_settings()
  return Redis.from_url(
    settings.redis_url,
    socket_connect_timeout=1,
    socket_timeout=1,
  )


def get_default_queue() -> Queue:
  return Queue("default", connection=get_redis_connection())


def check_redis() -> bool:
  try:
    return bool(get_redis_connection().ping())
  except Exception:
    return False
