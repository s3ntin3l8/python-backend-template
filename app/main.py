import logging

from fastapi import FastAPI

from app.core.logging import setup_logging

app = FastAPI(title="FastAPI Template")
# The handler sits on the package logger, so the records of every `app.*` module
# (`logging.getLogger(__name__)`) reach it, not only this one's.
setup_logging("app")
logger = logging.getLogger(__name__)


@app.get("/")
async def root() -> dict[str, str]:
    logger.info("Hello World request")
    return {"message": "Hello World"}


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "healthy"}
