"""
app.py

FastAPI application entry point for Task 24 - Launch Rehearsal.

Starts the API service and registers routes.
"""

from fastapi import FastAPI

import config

from src.routes import router
from src.logger import get_logger


# Initialize logger
logger = get_logger()


try:

    app = FastAPI(
        title=config.API_TITLE,
        version=config.API_VERSION,
        description=config.API_DESCRIPTION,
    )


    # Register API routes
    app.include_router(
        router
    )


    logger.info(
        "Task 24 FastAPI application initialized successfully."
    )


except Exception as e:

    logger.exception(
        f"FastAPI initialization failed: {e}"
    )

    raise


@app.on_event("startup")
def startup_event():
    """
    Executes when API starts.
    """

    logger.info(
        "=========================================="
    )

    logger.info(
        "Task 24 Launch Rehearsal API Started"
    )

    logger.info(
        "Fairness Close + Model Sign-off Service Ready"
    )

    logger.info(
        "=========================================="
    )


@app.on_event("shutdown")
def shutdown_event():
    """
    Executes when API stops.
    """

    logger.info(
        "Task 24 API shutdown completed."
    )