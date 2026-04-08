from fastapi.testclient import TestClient

from app.main import app


def test_health_endpoint_returns_expected_shape() -> None:
  client = TestClient(app)

  response = client.get("/health")

  assert response.status_code == 200
  payload = response.json()

  assert payload["service"] == "api"
  assert payload["status"] in {"ok", "degraded"}
  assert payload["database"] in {"online", "offline"}
  assert payload["redis"] in {"online", "offline"}
  assert payload["objectStorage"] == "configured"
