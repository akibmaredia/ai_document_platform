from __future__ import annotations

from fastapi import APIRouter

from app.core.config import get_settings
from app.core.constants import API_SERVICE_NAME
from app.db.session import check_database
from app.schemas.health import HealthResponse
from app.workers.queue import check_redis

router = APIRouter(tags=["system"])


def _state_label(is_available: bool) -> str:
  return "online" if is_available else "offline"


@router.get("/health", response_model=HealthResponse)
def read_health() -> HealthResponse:
  settings = get_settings()
  database_ok = check_database()
  redis_ok = check_redis()
  object_storage_configured = bool(settings.minio_endpoint)

  status = "ok" if database_ok and redis_ok else "degraded"

  return HealthResponse(
    status=status,
    service=API_SERVICE_NAME,
    environment=settings.app_env,
    version=settings.app_version,
    database=_state_label(database_ok),
    redis=_state_label(redis_ok),
    objectStorage="configured" if object_storage_configured else "offline",
  )
