import secrets
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.security import get_db
from app.models.api_key import APIKey

router = APIRouter(prefix="/admin", tags=["admin"])

@router.post("/api-keys")
def create_api_key(
    owner: str,
    scope: str,
    is_internal: bool = False,
    db: Session = Depends(get_db),
):
    key = secrets.token_hex(24)

    api_key = APIKey(
        key=key,
        owner=owner,
        scope=scope,
        is_internal=is_internal,
    )

    db.add(api_key)
    db.commit()
    db.refresh(api_key)

    return {
        "api_key": api_key.key,
        "owner": api_key.owner,
        "scope": api_key.scope,
    }
