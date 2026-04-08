from fastapi import APIRouter

from app.schemas.auth import LoginRequest, LoginResponse

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=LoginResponse)
def login(payload: LoginRequest) -> LoginResponse:
  return LoginResponse(
    access_token=f"dev-{payload.email.replace('@', '_at_')}",
    token_type="bearer",
  )
