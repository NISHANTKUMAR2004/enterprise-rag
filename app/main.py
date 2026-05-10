import logging

from fastapi import FastAPI

from app.api.health import router as health_router
from app.core.config import settings
from app.core.logging import setup_logging


setup_logging()

logger = logging.getLogger(__name__)

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)


app.include_router(health_router)


@app.on_event("startup")
async def startup_event() -> None:
    logger.info("Starting Enterprise RAG Backend")


@app.on_event("shutdown")
async def shutdown_event() -> None:
    logger.info("Shutting down Enterprise RAG Backend")