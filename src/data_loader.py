"""
data_loader.py

Loads all input datasets required for Task 24.
"""

from pathlib import Path

import pandas as pd

import config
from src.exceptions import (
    DataFileNotFoundError,
    EmptyDataError,
    InvalidColumnError,
)
from src.logger import get_logger

logger = get_logger()


def load_csv(file_path: Path, required_columns: list) -> pd.DataFrame:
    """
    Load and validate a CSV file.

    Parameters
    ----------
    file_path : Path
        CSV file path.
    required_columns : list
        Required columns.

    Returns
    -------
    pd.DataFrame
    """

    try:
        logger.info(f"Loading file: {file_path.name}")

        if not file_path.exists():
            raise DataFileNotFoundError(
                f"File not found: {file_path}"
            )

        df = pd.read_csv(file_path)

        if df.empty:
            raise EmptyDataError(
                f"{file_path.name} contains no records."
            )

        missing_columns = [
            column
            for column in required_columns
            if column not in df.columns
        ]

        if missing_columns:
            raise InvalidColumnError(
                f"Missing columns in {file_path.name}: "
                f"{', '.join(missing_columns)}"
            )

        logger.info(
            f"{file_path.name} loaded successfully "
            f"({len(df)} records)."
        )

        return df

    except Exception as e:
        logger.exception(
            f"Failed to load {file_path.name}: {e}"
        )
        raise


def load_students() -> pd.DataFrame:
    """
    Load students dataset.
    """

    return load_csv(
        config.STUDENTS_FILE,
        config.REQUIRED_STUDENT_COLUMNS,
    )


def load_jobs() -> pd.DataFrame:
    """
    Load jobs dataset.
    """

    return load_csv(
        config.JOBS_FILE,
        config.REQUIRED_JOB_COLUMNS,
    )


def load_recommendations() -> pd.DataFrame:
    """
    Load recommendations dataset.
    """

    return load_csv(
        config.RECOMMENDATIONS_FILE,
        config.REQUIRED_RECOMMENDATION_COLUMNS,
    )


def load_all_data() -> tuple:
    """
    Load all datasets.

    Returns
    -------
    tuple
        students_df, jobs_df, recommendations_df
    """

    try:
        logger.info("=" * 60)
        logger.info("Loading all datasets...")
        logger.info("=" * 60)

        students = load_students()
        jobs = load_jobs()
        recommendations = load_recommendations()

        logger.info("All datasets loaded successfully.")

        return students, jobs, recommendations

    except Exception as e:
        logger.exception(
            f"Dataset loading failed: {e}"
        )
        raise