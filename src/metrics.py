"""
metrics.py

Performance metrics and baseline comparison
for Task 24 - Launch Rehearsal.

"""

import json

import config

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
)

from src.logger import get_logger


logger = get_logger()



def calculate_metrics(
    recommendations_df
):
    """
    Calculate model performance metrics.

    Includes:
    - Accuracy
    - Precision
    - Recall
    - F1 Score
    - False Positive Rate
    - Coverage
    - Match quality
    - Baseline comparison
    """

    try:

        logger.info("=" * 60)
        logger.info("Calculating Model Metrics")
        logger.info("=" * 60)



        df = recommendations_df.copy()



        # ----------------------------------
        # Validate columns
        # ----------------------------------

        required_columns = [

            "match_score",
            "status"

        ]


        missing_columns = [

            col
            for col in required_columns
            if col not in df.columns

        ]


        if missing_columns:

            raise ValueError(
                f"Missing columns for metrics: {missing_columns}"
            )



        # ----------------------------------
        # Generate labels
        # ----------------------------------

        logger.info(
            "Generating evaluation labels."
        )


        # Ground truth
        # High match score = relevant

        y_true = (

            df["match_score"]
            >= config.MATCH_THRESHOLD

        ).astype(int)



        # Model prediction

        y_pred = (

            df["status"]
            ==
            "RECOMMENDED"

        ).astype(int)



        # ----------------------------------
        # Classification metrics
        # ----------------------------------

        accuracy = accuracy_score(
            y_true,
            y_pred
        )


        precision = precision_score(
            y_true,
            y_pred,
            zero_division=0
        )


        recall = recall_score(
            y_true,
            y_pred,
            zero_division=0
        )


        f1 = f1_score(
            y_true,
            y_pred,
            zero_division=0
        )



        cm = confusion_matrix(
            y_true,
            y_pred,
            labels=[0,1]
        )


        tn, fp, fn, tp = cm.ravel()



        false_positive_rate = (

            fp / (fp + tn)

            if (fp + tn) > 0

            else 0

        )



        # ----------------------------------
        # Recommendation quality metrics
        # ----------------------------------


        recommended_df = df[
            df["status"]
            ==
            "RECOMMENDED"
        ]



        recommendation_count = len(
            recommended_df
        )


        coverage = (

            recommendation_count / len(df)

            if len(df) > 0

            else 0

        )



        average_match_score = (

            df["match_score"]
            .mean()

        )



        # ----------------------------------
        # Baseline comparison
        # ----------------------------------

        """
        Baseline:
        Simple threshold based matcher

        Model:
        Current recommendation engine
        """


        baseline_prediction = (

            df["match_score"]
            >= config.MATCH_THRESHOLD

        ).astype(int)



        baseline_precision = precision_score(

            y_true,

            baseline_prediction,

            zero_division=0

        )



        model_improvement = (

            precision -
            baseline_precision

        )



        # ----------------------------------
        # Distribution analysis
        # ----------------------------------

        class_distribution = {


            "positive_matches":

                int(
                    y_true.sum()
                ),


            "negative_matches":

                int(
                    len(y_true)
                    -
                    y_true.sum()
                )

        }



        # ----------------------------------
        # Final report
        # ----------------------------------


        metrics = {


            "total_recommendations":

                int(len(df)),



            "accuracy":

                round(
                    float(accuracy),
                    4
                ),



            "precision":

                round(
                    float(precision),
                    4
                ),



            "recall":

                round(
                    float(recall),
                    4
                ),



            "f1_score":

                round(
                    float(f1),
                    4
                ),



            "false_positive_rate":

                round(
                    float(false_positive_rate),
                    4
                ),



            "recommendation_coverage":

                round(
                    float(coverage),
                    4
                ),



            "average_match_score":

                round(
                    float(average_match_score),
                    2
                ),



            "true_positive":

                int(tp),



            "true_negative":

                int(tn),



            "false_positive":

                int(fp),



            "false_negative":

                int(fn),



            # Task 24 baseline evidence

            "baseline": {

                "method":
                    "match_score_threshold",

                "precision":
                    round(
                        float(baseline_precision),
                        4
                    )

            },



            "model_improvement_over_baseline":

                round(
                    float(model_improvement),
                    4
                ),



            "class_distribution":

                class_distribution

        }



        # ----------------------------------
        # Save report
        # ----------------------------------

        with open(
            config.METRICS_REPORT_FILE,
            "w",
            encoding="utf-8"
        ) as file:


            json.dump(
                metrics,
                file,
                indent=4
            )



        # ----------------------------------
        # Logging
        # ----------------------------------

        logger.info(
            "Metrics calculated successfully."
        )


        logger.info("Metric Results:")


        logger.info(
            f"Accuracy              : {metrics['accuracy']}"
        )

        logger.info(
            f"Precision             : {metrics['precision']}"
        )

        logger.info(
            f"Recall                : {metrics['recall']}"
        )

        logger.info(
            f"F1 Score              : {metrics['f1_score']}"
        )

        logger.info(
            f"False Positive Rate   : {metrics['false_positive_rate']}"
        )

        logger.info(
            f"Coverage              : {metrics['recommendation_coverage']}"
        )

        logger.info(
            f"Average Match Score   : {metrics['average_match_score']}"
        )


        logger.info(
            f"Baseline Precision    : "
            f"{metrics['baseline']['precision']}"
        )


        logger.info(
            f"Model Improvement    : "
            f"{metrics['model_improvement_over_baseline']}"
        )


        return metrics



    except Exception as e:


        logger.exception(
            f"Metrics calculation failed: {e}"
        )

        raise