from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text
from app.core.config import settings
from app.core.logger import configure_logging, get_logger
from app.db.engine import engine

logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifecycle manager.
    Executes once on startup and once on shutdown.
    """

    # ==========================
    # Startup
    # ==========================

    configure_logging(settings)

    try:
        async with engine.begin() as conn:
            await conn.execute(text("SELECT 1"))

        logger.info("Database connection established.")
    except Exception:
        logger.exception("Failed to connect to database.")
        raise

    logger.info("Starting %s...", settings.app_name)


    yield

    # ==========================
    # Shutdown
    # ==========================
    await engine.dispose()

    try:
        yield
    finally:
        logger.info("Stopping %s...", settings.app_name)