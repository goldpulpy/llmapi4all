"""Main entry point for the application."""

import logging

import uvicorn
from fastapi import FastAPI

from llmapi4all.shared import config

logging.basicConfig(
    level=config.log_level.value,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)

app = FastAPI(title="llmapi4all")
if __name__ == "__main__":
    logger.info(
        "Starting the application..., loglevel=%s",
        config.log_level.value,
    )
    uvicorn.run(app, host=config.host, port=config.port)
