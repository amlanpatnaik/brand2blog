from fastapi import APIRouter
from app.core.config import settings

router = APIRouter()


@router.get("/health")
async def health():
    return {
        "status": "healthy",
        "default_provider": settings.DEFAULT_PROVIDER,
        "default_model": settings.DEFAULT_MODEL,
        "tavily_enabled": bool(settings.TAVILY_API_KEY),
        "quality_threshold": settings.QUALITY_THRESHOLD,
        "max_rewrite_attempts": settings.MAX_REWRITE_ATTEMPTS,
    }
