from fastapi import APIRouter

router = APIRouter(prefix="/ai/chatbot", tags=["AI Chatbot"])


@router.get("/")
def ai_chatbot_root():
    """AI Chatbot — placeholder endpoint."""
    return {"module": "ai_chatbot", "status": "ready for development"}
