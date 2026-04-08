from __future__ import annotations

from fastapi import APIRouter

from app.core.config import get_settings
from app.db.session import check_database
from app.workers.queue import check_redis

router = APIRouter(tags=["system"])


def _state_label(is_available: bool) -> str:
  return "online" if is_available else "offline"


@router.get("/health")
def read_health() -> dict[str, str]:
  settings = get_settings()
  database_ok = check_database()
  redis_ok = check_redis()
  object_storage_configured = bool(settings.minio_endpoint)

  status = "ok" if database_ok and redis_ok else "degraded"

  return {
    "status": status,
    "service": "api",
    "environment": settings.app_env,
    "version": settings.app_version,
    "database": _state_label(database_ok),
    "redis": _state_label(redis_ok),
    "objectStorage": "configured" if object_storage_configured else "offline",
  }
