"""Tests for Supabase JWT auth on the /me endpoint."""

import time

import jwt
from fastapi.testclient import TestClient


def _make_token(secret: str, **overrides) -> str:
    now = int(time.time())
    payload = {
        "sub": "11111111-1111-1111-1111-111111111111",
        "email": "user@example.com",
        "role": "authenticated",
        "aud": "authenticated",
        "iat": now,
        "exp": now + 3600,
    }
    payload.update(overrides)
    return jwt.encode(payload, secret, algorithm="HS256")


def test_me_requires_token(client: TestClient) -> None:
    resp = client.get("/me")
    assert resp.status_code == 401


def test_me_rejects_invalid_token(client: TestClient) -> None:
    resp = client.get("/me", headers={"Authorization": "Bearer not-a-jwt"})
    assert resp.status_code == 401


def test_me_rejects_expired_token(client: TestClient, jwt_secret: str) -> None:
    token = _make_token(jwt_secret, exp=int(time.time()) - 10)
    resp = client.get("/me", headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 401


def test_me_accepts_valid_token(client: TestClient, jwt_secret: str) -> None:
    token = _make_token(jwt_secret)
    resp = client.get("/me", headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 200
    body = resp.json()
    assert body["id"] == "11111111-1111-1111-1111-111111111111"
    assert body["email"] == "user@example.com"
