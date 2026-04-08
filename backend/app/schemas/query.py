from __future__ import annotations

from pydantic import BaseModel, Field


class QueryRequest(BaseModel):
  question: str = Field(min_length=3)
  document_ids: list[str] = Field(default_factory=list)


class Citation(BaseModel):
  document_id: str
  snippet: str


class QueryResponse(BaseModel):
  answer: str
  citations: list[Citation] = Field(default_factory=list)
  status: str
