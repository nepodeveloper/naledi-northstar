"""Supabase JWT authentication for FastAPI.

The frontend authenticates with Supabase Auth (via `@supabase/ssr`) and sends the
resulting access token as a Bearer token. This module verifies that token using
the project's JWT secret (HS256) and exposes the authenticated user to routes via
the `get_current_user` dependency.
"""

from __future__ import annotations

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel

from app.core.config import Settings, get_settings

# auto_error=False lets us return a clean 401 instead of FastAPI's default.
_bearer = HTTPBearer(auto_error=False)


class CurrentUser(BaseModel):
    """The authenticated principal extracted from a verified Supabase JWT."""

    id: str
    email: str | None = None
    role: str | None = None
    # Raw claims, useful for tenant/role logic in later phases.
    claims: dict


def _unauthorized(detail: str) -> HTTPException:
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=detail,
        headers={"WWW-Authenticate": "Bearer"},
    )


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(_bearer),
    settings: Settings = Depends(get_settings),
) -> CurrentUser:
    """Verify the Bearer token and return the current user.

    Raises 401 if the token is missing, malformed, expired, or fails signature
    or audience validation.
    """
    if credentials is None or not credentials.credentials:
        raise _unauthorized("Missing authentication token")

    if not settings.supabase_jwt_secret:
        # Misconfiguration — fail closed rather than letting requests through.
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Auth is not configured (SUPABASE_JWT_SECRET is unset)",
        )

    token = credentials.credentials
    try:
        payload = jwt.decode(
            token,
            settings.supabase_jwt_secret,
            algorithms=["HS256"],
            audience=settings.supabase_jwt_audience,
        )
    except jwt.ExpiredSignatureError as exc:
        raise _unauthorized("Token has expired") from exc
    except jwt.InvalidTokenError as exc:
        raise _unauthorized("Invalid authentication token") from exc

    user_id = payload.get("sub")
    if not user_id:
        raise _unauthorized("Token is missing a subject claim")

    return CurrentUser(
        id=user_id,
        email=payload.get("email"),
        role=payload.get("role"),
        claims=payload,
    )
