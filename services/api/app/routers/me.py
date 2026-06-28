"""Authenticated user endpoint — verifies the end-to-end auth flow."""

from fastapi import APIRouter, Depends

from app.core.auth import CurrentUser, get_current_user

router = APIRouter(prefix="/me", tags=["me"])


@router.get("", response_model=CurrentUser)
def read_me(user: CurrentUser = Depends(get_current_user)) -> CurrentUser:
    """Return the currently authenticated user (requires a valid Supabase JWT)."""
    return user
