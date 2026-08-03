"""
validator.py

Data validation module for Task 24 - Launch Rehearsal.
"""

import pandas as pd

import config
from src.exceptions import (
    DuplicateDataError,
    InvalidMatchScoreError,
    MissingExplanationError,
    ValidationError,
)
from src.logger import get_logger

logger = get_logger()


def validate_students(df: pd.DataFrame) -> None:
    """
    Validate students dataset.
    """

    try:
        logger.info("Validating students dataset...")

        if df["student_id"].duplicated().any():
            raise DuplicateDataError(
                "Duplicate student_id values found."
            )

        logger.info("Students dataset validation passed.")

    except Exception as e:
        logger.exception(f"Student validation failed: {e}")
        raise


def validate_jobs(df: pd.DataFrame) -> None:
    """
    Validate jobs dataset.
    """

    try:
        logger.info("Validating jobs dataset...")

        if df["job_id"].duplicated().any():
            raise DuplicateDataError(
                "Duplicate job_id values found."
            )

        logger.info("Jobs dataset validation passed.")

    except Exception as e:
        logger.exception(f"Job validation failed: {e}")
        raise


def validate_recommendations(df: pd.DataFrame) -> None:
    """
    Validate recommendation dataset.
    """

    try:
        logger.info("Validating recommendations...")

        # Match score validation
        invalid_scores = df[
            (df["match_score"] < config.MIN_MATCH_SCORE)
            | (df["match_score"] > config.MAX_MATCH_SCORE)
        ]

        if not invalid_scores.empty:
            raise InvalidMatchScoreError(
                "Recommendation contains invalid match_score."
            )

        # Missing explanation
        if (
            df["reason"]
            .fillna("")
            .str.strip()
            .eq("")
            .any()
        ):
            raise MissingExplanationError(
                "Recommendation reason cannot be empty."
            )

        logger.info("Recommendations validation passed.")

    except Exception as e:
        logger.exception(
            f"Recommendation validation failed: {e}"
        )
        raise


def validate_all(
    students: pd.DataFrame,
    jobs: pd.DataFrame,
    recommendations: pd.DataFrame,
) -> None:
    """
    Validate all datasets before launch.
    """

    try:
        logger.info("=" * 60)
        logger.info("Starting validation...")
        logger.info("=" * 60)

        validate_students(students)
        validate_jobs(jobs)
        validate_recommendations(recommendations)

        logger.info("All validations passed successfully.")

    except Exception as e:
        logger.exception(f"Validation failed: {e}")
        raise ValidationError(str(e))