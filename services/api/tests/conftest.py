"""Pytest fixtures shared across the test suite."""

import os

import pytest

# Ensure a deterministic auth secret for token-signing tests before settings load.
os.environ.setdefault("SUPABASE_JWT_SECRET", "test-secret-do-not-use-in-prod")
os.environ.setdefault("ENVIRONMENT", "test")

from fastapi.testclient import TestClient  # noqa: E402

from app.core.config import get_settings  # noqa: E402
from app.main import app  # noqa: E402


@pytest.fixture
def client() -> TestClient:
    get_settings.cache_clear()
    return TestClient(app)


@pytest.fixture
def jwt_secret() -> str:
    return os.environ["SUPABASE_JWT_SECRET"]
