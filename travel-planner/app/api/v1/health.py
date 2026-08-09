from fastapi import APIRouter

from app.core.config import settings
from app.core.logger import logger

router = APIRouter()


@router.get("")
def health_check():
    logger.info("Health check requested")
    return {
        "status": "healthy",
        "environment": settings.app_env,
        "version": settings.app_version,
    }
