from fastapi import APIRouter

from app.schemas.query import Citation, QueryRequest, QueryResponse

router = APIRouter(tags=["query"])


@router.post("/query", response_model=QueryResponse)
def query_documents(payload: QueryRequest) -> QueryResponse:
  citations: list[Citation] = []

  for document_id in payload.document_ids[:2]:
    citations.append(
      Citation(
        document_id=document_id,
        snippet="Placeholder citation. Replace this with retrieved chunk text.",
      )
    )

  return QueryResponse(
    answer=f"Question received: {payload.question}",
    citations=citations,
    status="placeholder",
  )
