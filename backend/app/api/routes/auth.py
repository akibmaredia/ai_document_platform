from fastapi import APIRouter

from app.core.security import build_dev_access_token
from app.schemas.auth import LoginRequest, LoginResponse

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=LoginResponse)
def login(payload: LoginRequest) -> LoginResponse:
  return LoginResponse(
    access_token=build_dev_access_token(payload.email),
    token_type="bearer",
  )
