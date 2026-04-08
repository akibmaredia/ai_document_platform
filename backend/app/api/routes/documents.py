from __future__ import annotations

from fastapi import APIRouter, File, UploadFile, status

from app.schemas.documents import DocumentSummary, ImportDocumentRequest

router = APIRouter(tags=["documents"])


@router.get("/documents", response_model=list[DocumentSummary])
def list_documents() -> list[DocumentSummary]:
  return []


@router.post("/documents/import", status_code=status.HTTP_202_ACCEPTED)
def import_document(payload: ImportDocumentRequest) -> dict[str, str]:
  title = payload.title or "Untitled import"
  return {
    "status": "queued",
    "title": title,
    "source_url": str(payload.url),
  }


@router.post("/documents/upload", status_code=status.HTTP_202_ACCEPTED)
async def upload_document(file: UploadFile = File(...)) -> dict[str, str]:
  return {
    "status": "accepted",
    "filename": file.filename or "unnamed-file",
  }
