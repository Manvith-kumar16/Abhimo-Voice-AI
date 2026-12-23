from fastapi import APIRouter

from app.core.config import get_settings
from app.services.knowledge_base import get_public_knowledge_status

router = APIRouter(prefix="/knowledge", tags=["Knowledge Base"])


@router.get("/status", summary="Knowledge base status and aggregate statistics")
async def knowledge_status() -> dict:
    """Return read-only knowledge base validation status and counts."""
    settings = get_settings()
    return get_public_knowledge_status(settings.knowledge_base_path)
