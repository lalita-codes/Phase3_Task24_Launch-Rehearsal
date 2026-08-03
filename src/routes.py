"""
routes.py

FastAPI routes for Task 24 - Launch Rehearsal.

"""

from fastapi import APIRouter, HTTPException, status

from src.logger import get_logger

from src.data_loader import load_all_data
from src.validator import validate_all

from src.feature_pipeline import build_feature_table
from src.matcher import generate_recommendations

from src.fairness_close import run_fairness_audit
from src.metrics import calculate_metrics
from src.explainability import generate_explainability_report

from src.launch_checks import run_launch_checks
from src.model_signoff import generate_model_signoff


router = APIRouter()

logger = get_logger()


# ============================================================
# HOME
# ============================================================

@router.get("/")
def home():
    """
    API information.
    """

    return {
        "project": "PlaceMux",
        "task": "Task 24 - Launch Rehearsal",
        "purpose": "Fairness Close + Model Sign-off",
        "status": "running"
    }


# ============================================================
# HEALTH CHECK
# ============================================================

@router.get("/health")
def health_check():
    """
    Service health check.
    """

    try:

        return {
            "status": "healthy",
            "service": "Task24 Launch Rehearsal API"
        }

    except Exception as e:

        logger.exception(
            f"Health check failed: {e}"
        )

        raise HTTPException(
            status_code=500,
            detail="Service unavailable"
        )


# ============================================================
# COMPLETE PIPELINE
# ============================================================

@router.post("/launch-rehearsal")
def launch_rehearsal():
    """
    Execute complete Task 24 pipeline.

    Flow:

    Load Data
        |
    Validate
        |
    Feature Engineering
        |
    Matching
        |
    Fairness Audit
        |
    Metrics
        |
    Explainability
        |
    Launch Checks
        |
    Model Sign-off
    """

    try:

        logger.info(
            "Launch rehearsal API started"
        )


        # -----------------------------
        # Load data
        # -----------------------------

        students, jobs, recommendations = (
            load_all_data()
        )


        # -----------------------------
        # Validation
        # -----------------------------

        validate_all(
            students,
            jobs,
            recommendations
        )


        # -----------------------------
        # Feature pipeline
        # -----------------------------

        features = build_feature_table(
            students,
            jobs
        )


        # -----------------------------
        # Recommendation generation
        # -----------------------------

        prediction_output = (
            generate_recommendations(
                features
            )
        )


        # -----------------------------
        # Fairness
        # -----------------------------

        fairness_report = (
            run_fairness_audit(
                prediction_output,
                students
            )
        )


        # -----------------------------
        # Metrics
        # -----------------------------

        metrics_report = (
            calculate_metrics(
                recommendations
            )
        )


        # -----------------------------
        # Explainability
        # -----------------------------

        explanation_report = (
            generate_explainability_report(
                prediction_output
            )
        )


        # -----------------------------
        # Launch checks
        # -----------------------------

        launch_report = (
            run_launch_checks(
                fairness_report,
                metrics_report,
                explanation_report
            )
        )


        # -----------------------------
        # Final sign-off
        # -----------------------------

        signoff = (
            generate_model_signoff(
                launch_report
            )
        )


        return {

            "message":
                "Launch rehearsal completed",

            "fairness":
                fairness_report,

            "metrics":
                metrics_report,

            "launch_checks":
                launch_report,

            "model_signoff":
                signoff

        }


    except Exception as e:

        logger.exception(
            f"Launch rehearsal failed: {e}"
        )


        raise HTTPException(

            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,

            detail=str(e)

        )


# ============================================================
# FAIRNESS AUDIT
# ============================================================

@router.post("/fairness-audit")
def fairness_audit():

    """
    Run fairness audit independently.
    """

    try:

        students, jobs, recommendations = (
            load_all_data()
        )


        validate_all(
            students,
            jobs,
            recommendations
        )


        result = run_fairness_audit(
            recommendations,
            students
        )


        return result


    except Exception as e:

        logger.exception(
            f"Fairness audit failed: {e}"
        )

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )


# ============================================================
# METRICS
# ============================================================

@router.get("/metrics")
def get_metrics():

    """
    Return model evaluation metrics.
    """

    try:

        _, _, recommendations = (
            load_all_data()
        )


        return calculate_metrics(
            recommendations
        )


    except Exception as e:

        logger.exception(
            f"Metrics endpoint failed: {e}"
        )


        raise HTTPException(

            status_code=500,

            detail=str(e)

        )


# ============================================================
# MODEL SIGNOFF
# ============================================================

@router.get("/signoff")
def model_signoff():

    """
    Return final model launch decision.
    """

    try:

        students, jobs, recommendations = (
            load_all_data()
        )


        features = build_feature_table(
            students,
            jobs
        )


        predictions = generate_recommendations(
            features
        )


        fairness = run_fairness_audit(
            predictions,
            students
        )


        metrics = calculate_metrics(
            recommendations
        )


        explanation = (
            generate_explainability_report(
                predictions
            )
        )


        checks = run_launch_checks(
            fairness,
            metrics,
            explanation
        )


        return generate_model_signoff(
            checks
        )


    except Exception as e:

        logger.exception(
            f"Signoff generation failed: {e}"
        )


        raise HTTPException(

            status_code=500,

            detail=str(e)

        )