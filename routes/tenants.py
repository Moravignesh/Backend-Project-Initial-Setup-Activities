from fastapi import APIRouter

router = APIRouter(prefix="/tenants", tags=["Tenants"])


@router.get("/")
def tenants_root():
    """Tenants — placeholder endpoint."""
    return {"module": "tenants", "status": "ready for development"}
