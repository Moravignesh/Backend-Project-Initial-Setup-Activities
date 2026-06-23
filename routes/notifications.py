from fastapi import APIRouter

router = APIRouter(prefix="/notifications", tags=["Notifications"])


@router.get("/")
def notifications_root():
    """Notifications — placeholder endpoint."""
    return {"module": "notifications", "status": "ready for development"}
