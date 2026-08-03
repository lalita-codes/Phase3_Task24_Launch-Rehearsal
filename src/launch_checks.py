"""
launch_checks.py

Pre-launch validation checks for Task 24.
"""

import config
from src.logger import get_logger

logger = get_logger()


def run_launch_checks(
    fairness_report: dict,
    metrics_report: dict,
    explainability_report: list,
) -> dict:
    """
    Perform launch readiness checks.

    Returns
    -------
    dict
        Launch validation results
    """

    try:

        logger.info("=" * 60)
        logger.info("Running Launch Readiness Checks")
        logger.info("=" * 60)

        checks = {}

        # ---------------------------------------------------------
        # Fairness Check
        # ---------------------------------------------------------

        checks["fairness"] = (
            fairness_report["fairness_status"]
            == config.STATUS_PASS
        )

        # ---------------------------------------------------------
        # Precision Check
        # ---------------------------------------------------------

        checks["precision"] = (
            metrics_report["precision"]
            >= config.MIN_PRECISION
        )

        # ---------------------------------------------------------
        # Recall Check
        # ---------------------------------------------------------

        checks["recall"] = (
            metrics_report["recall"]
            >= config.MIN_RECALL
        )

        # ---------------------------------------------------------
        # False Positive Rate Check
        # ---------------------------------------------------------

        checks["false_positive_rate"] = (
            metrics_report["false_positive_rate"]
            <= config.MAX_FALSE_POSITIVE_RATE
        )

        # ---------------------------------------------------------
        # Explainability Check
        # ---------------------------------------------------------

        checks["explainability"] = (
            len(explainability_report) > 0
        )

        # ---------------------------------------------------------
        # Final Launch Decision
        # ---------------------------------------------------------

        checks["launch_ready"] = all(checks.values())

        logger.info("Launch checks completed.")

        logger.info(
            f"Fairness Check       : {'PASS' if checks['fairness'] else 'FAIL'}"
        )

        logger.info(
            f"Precision Check      : {'PASS' if checks['precision'] else 'FAIL'} "
            f"(Threshold: {config.MIN_PRECISION})"
        )

        logger.info(
            f"Recall Check         : {'PASS' if checks['recall'] else 'FAIL'} "
            f"(Threshold: {config.MIN_RECALL})"
        )

        logger.info(
            f"False Positive Rate  : {'PASS' if checks['false_positive_rate'] else 'FAIL'} "
            f"(Max: {config.MAX_FALSE_POSITIVE_RATE})"
        )

        logger.info(
            f"Explainability Check : {'PASS' if checks['explainability'] else 'FAIL'}"
        )

        logger.info("-" * 60)

        logger.info(
            f"Launch Ready         : {'YES' if checks['launch_ready'] else 'NO'}"
        )

        logger.info("=" * 60)

        return checks

    except Exception as e:

        logger.exception(
            f"Launch checks failed: {e}"
        )

        raise