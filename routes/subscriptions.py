from fastapi import APIRouter

router = APIRouter(prefix="/subscriptions", tags=["Subscriptions"])


@router.get("/")
def subscriptions_root():
    """Subscriptions — placeholder endpoint."""
    return {"module": "subscriptions", "status": "ready for development"}
