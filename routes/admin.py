from fastapi import APIRouter

router = APIRouter(prefix="/admin", tags=["Admin"])


@router.get("/")
def admin_root():
    """Admin — placeholder endpoint."""
    return {"module": "admin", "status": "ready for development"}
