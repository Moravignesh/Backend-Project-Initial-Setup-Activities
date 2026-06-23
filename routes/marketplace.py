from fastapi import APIRouter

router = APIRouter(prefix="/marketplace", tags=["Marketplace"])


@router.get("/")
def marketplace_root():
    """Marketplace — placeholder endpoint."""
    return {"module": "marketplace", "status": "ready for development"}
