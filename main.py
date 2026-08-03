"""
main.py

CLI pipeline runner for Task 24 - Launch Rehearsal.

Complete production launch rehearsal workflow.
"""


import time
import json
import joblib
from pathlib import Path


import config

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

from src.performance_report import generate_performance_report



logger = get_logger()



# ============================================================
# MODEL ARTIFACT GENERATION
# ============================================================

def save_model_artifacts(
    metrics_report,
    signoff_report
):

    """
    Save recommendation model and metadata.
    """


    try:

        models_path = Path("models")

        models_path.mkdir(
            exist_ok=True
        )


        # -----------------------------------
        # Dummy production model object
        # -----------------------------------

        recommendation_model = {

            "model_name":
                "PlaceMux Recommendation Ranker",

            "model_type":
                "Rule Based Matching Model",

            "version":
                "1.0",

            "features":[

                "skills_overlap",
                "experience_years",
                "cgpa",
                "verified_score"

            ]

        }



        joblib.dump(

            recommendation_model,

            models_path /
            "recommendation_model.pkl"

        )



        metadata = {


            "model_name":
                "PlaceMux Recommendation Model",


            "version":
                "1.0",


            "task":
                "Task 24 - Launch Rehearsal",


            "purpose":
                "Fairness Close + Model Sign-off",


            "metrics":
                metrics_report,


            "approval_status":
                signoff_report["status"],


            "production_ready":
                signoff_report["approval"]


        }



        with open(

            models_path /
            "model_metadata.json",

            "w",

            encoding="utf-8"

        ) as file:


            json.dump(

                metadata,

                file,

                indent=4

            )



        logger.info(
            "Model artifacts generated successfully."
        )



    except Exception as e:


        logger.exception(
            f"Model artifact generation failed: {e}"
        )

        raise




# ============================================================
# LAUNCH REPORT GENERATION
# ============================================================


def generate_launch_report(

        fairness_report,
        metrics_report,
        launch_report,
        signoff_report

):

    """
    Generate markdown launch report.
    """


    try:


        reports_path = Path("reports")

        reports_path.mkdir(
            exist_ok=True
        )



        report_content = f"""

# Task 24 - Launch Rehearsal Report


## Objective

Fairness close and model sign-off before production.


## Pipeline Status

Completed successfully.


## Fairness Audit


Status:

{fairness_report.get("fairness_status")}



## Model Metrics


| Metric | Value |
|---|---|
| Accuracy | {metrics_report.get("accuracy")} |
| Precision | {metrics_report.get("precision")} |
| Recall | {metrics_report.get("recall")} |
| F1 Score | {metrics_report.get("f1_score")} |
| False Positive Rate | {metrics_report.get("false_positive_rate")} |
| Coverage | {metrics_report.get("coverage")} |



## Launch Checks


Launch Ready:

{launch_report.get("launch_ready")}



## Final Sign-off


Status:

{signoff_report.get("status")}


Approval:

{signoff_report.get("approval")}



## Decision Reason


{signoff_report.get("decision_reason")}



## Recommendation


{signoff_report.get("recommended_action")}

"""


        with open(

            reports_path /
            "launch_report.md",

            "w",

            encoding="utf-8"

        ) as file:


            file.write(
                report_content
            )



        logger.info(
            "Launch report generated."
        )



    except Exception as e:

        logger.exception(
            f"Launch report generation failed: {e}"
        )

        raise





# ============================================================
# MAIN PIPELINE
# ============================================================


def run_pipeline():

    """
    Execute complete Task 24 pipeline.
    """


    pipeline_start = time.time()


    try:


        logger.info("=" * 70)

        logger.info(
            "Task 24 - Launch Rehearsal Started"
        )

        logger.info("=" * 70)



        # DATA LOADING

        students, jobs, recommendations = (

            load_all_data()

        )



        logger.info(
            f"Students loaded: {len(students)}"
        )

        logger.info(
            f"Jobs loaded: {len(jobs)}"
        )

        logger.info(
            f"Recommendations loaded: {len(recommendations)}"
        )



        # VALIDATION

        validate_all(

            students,

            jobs,

            recommendations

        )



        logger.info(
            "Data validation completed."
        )



        # FEATURES

        features = build_feature_table(

            students,

            jobs

        )



        logger.info(
            f"Features generated: {len(features)}"
        )



        # RECOMMENDATIONS

        recommendation_output = (

            generate_recommendations(

                features

            )

        )


        logger.info(

            f"{len(recommendation_output)} recommendations generated."

        )



        # FAIRNESS

        fairness_report = (

            run_fairness_audit(

                recommendation_output,

                students

            )

        )



        # METRICS

        metrics_report = (

            calculate_metrics(

                recommendations

            )

        )



        # EXPLAINABILITY

        explanation_report = (

            generate_explainability_report(

                recommendation_output

            )

        )



        # LAUNCH CHECKS

        launch_report = (

            run_launch_checks(

                fairness_report,

                metrics_report,

                explanation_report

            )

        )



        # SIGNOFF

        signoff_report = (

            generate_model_signoff(

                launch_report

            )

        )



        logger.info(
            f"Final Status: {signoff_report['status']}"
        )



        # SAVE MODEL FILES

        save_model_artifacts(

            metrics_report,

            signoff_report

        )



        # SAVE MARKDOWN REPORT

        generate_launch_report(

            fairness_report,

            metrics_report,

            launch_report,

            signoff_report

        )




        # PERFORMANCE

        pipeline_end = time.time()


        performance_report = (

            generate_performance_report(

                pipeline_start,

                pipeline_end,

                len(students),

                len(jobs),

                len(recommendation_output)

            )

        )



        logger.info("=" * 70)

        logger.info(
            "PERFORMANCE REPORT"
        )

        logger.info("=" * 70)



        logger.info(
            f"Runtime: {performance_report['runtime_seconds']} seconds"
        )

        logger.info(
            f"Throughput: {performance_report['throughput']} records/sec"
        )

        logger.info(
            f"Memory Usage: {performance_report['memory_usage_mb']} MB"
        )



        logger.info("=" * 70)



        return signoff_report



    except Exception as e:


        logger.exception(

            f"Pipeline execution failed: {e}"

        )

        raise





if __name__ == "__main__":

    run_pipeline()