from fastapi.testclient import TestClient


def test_health_endpoint_returns_expected_shape(client: TestClient) -> None:
  response = client.get("/health")

  assert response.status_code == 200
  payload = response.json()

  assert payload["service"] == "api"
  assert payload["status"] in {"ok", "degraded"}
  assert payload["database"] in {"online", "offline"}
  assert payload["redis"] in {"online", "offline"}
  assert payload["objectStorage"] == "configured"
