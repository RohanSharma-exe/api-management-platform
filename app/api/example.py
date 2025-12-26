from fastapi import APIRouter, Depends
from app.core.security import require_scope

router = APIRouter(prefix="/example", tags=["example"])

@router.get("/data")
def get_example_data(
    api_key=Depends(require_scope("example:read"))
):
    return {
        "message": "You have access to protected data",
        "owner": api_key.owner
    }
