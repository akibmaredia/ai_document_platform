from __future__ import annotations

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
  app_name: str = "AI Document Platform API"
  app_env: str = "local"
  app_version: str = "0.1.0"
  api_prefix: str = ""
  log_level: str = "INFO"

  database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/ai_document_platform"
  redis_url: str = "redis://localhost:6379/0"
  cors_origins: list[str] = Field(default_factory=lambda: ["http://localhost:3000"])

  minio_endpoint: str = "http://localhost:9000"
  minio_access_key: str = "minioadmin"
  minio_secret_key: str = "minioadmin"
  minio_bucket: str = "documents"

  ai_provider: str = "openai"
  openai_api_key: str = ""

  model_config = SettingsConfigDict(
    env_file=(".env", "../.env"),
    env_file_encoding="utf-8",
    case_sensitive=False,
  )


@lru_cache
def get_settings() -> Settings:
  return Settings()
