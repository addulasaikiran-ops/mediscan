from typing import Any

from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.supabase import get_supabase_admin

bearer_scheme = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
) -> dict[str, Any]:
    """Validate a Supabase access token with Supabase Auth."""
    if credentials is None or credentials.scheme.lower() != "bearer":
        raise HTTPException(status_code=401, detail="A valid Bearer access token is required.")

    try:
        response = get_supabase_admin().auth.get_user(credentials.credentials)
        user = response.user
        if user is None or not getattr(user, "id", None):
            raise ValueError("Supabase Auth returned no user.")
        return {"id": str(user.id), "email": getattr(user, "email", None)}
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=401, detail="The access token is invalid or expired.") from exc
