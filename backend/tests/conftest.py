from __future__ import annotations

"""Shared test fixtures for backend tests.

As the backend grows, this module should become the home for reusable fixtures
such as a FastAPI test client, temporary settings overrides, and seeded test
data for repositories or route tests.
"""

from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client() -> Generator[TestClient, None, None]:
  """Provide a shared FastAPI test client for route-level tests."""
  with TestClient(app) as test_client:
    yield test_client
