"""
logger.py

Centralized logging utility for Task 24 - Launch Rehearsal.
"""

import logging
from pathlib import Path

import config


def get_logger(name: str = config.LOGGER_NAME) -> logging.Logger:
    """
    Create and return a configured logger.

    Parameters
    ----------
    name : str
        Logger name.

    Returns
    -------
    logging.Logger
        Configured logger instance.
    """

    try:
        logger = logging.getLogger(name)

        # Avoid duplicate handlers
        if logger.hasHandlers():
            return logger

        logger.setLevel(logging.INFO)

        # Create log directory if it does not exist
        Path(config.LOGS_DIR).mkdir(parents=True, exist_ok=True)

        formatter = logging.Formatter(
            fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        # Console Handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(formatter)

        # File Handler
        file_handler = logging.FileHandler(
            config.LOG_FILE,
            mode="w",
            encoding="utf-8"
        )
        file_handler.setLevel(logging.INFO)
        file_handler.setFormatter(formatter)

        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

        logger.info("Logger initialized successfully.")

        return logger

    except Exception as e:
        raise RuntimeError(f"Failed to initialize logger: {e}") from e