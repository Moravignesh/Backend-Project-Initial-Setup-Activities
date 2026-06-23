from fastapi import APIRouter

router = APIRouter(prefix="/ai/resume", tags=["AI Resume"])


@router.get("/")
def ai_resume_root():
    """AI Resume — placeholder endpoint."""
    return {"module": "ai_resume", "status": "ready for development"}
