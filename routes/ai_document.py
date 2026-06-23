from fastapi import APIRouter

router = APIRouter(prefix="/ai/document", tags=["AI Document"])


@router.get("/")
def ai_document_root():
    """AI Document — placeholder endpoint."""
    return {"module": "ai_document", "status": "ready for development"}
