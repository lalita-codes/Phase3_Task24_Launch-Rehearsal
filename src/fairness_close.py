"""
fairness_close.py

Fairness audit and fairness close report
for Task 24 - Launch Rehearsal.
"""

import json
import pandas as pd

import config

from src.logger import get_logger

logger = get_logger()

FAIRNESS_ATTRIBUTE = config.FAIRNESS_ATTRIBUTE

MATCH_SCORE_THRESHOLD = getattr(
    config,
    "MATCH_THRESHOLD",
    60
)


def attach_attribute(
    recommendations_df: pd.DataFrame,
    students_df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Attach fairness attribute from student dataset.
    """

    try:

        logger.info(
            f"Attaching {FAIRNESS_ATTRIBUTE} information..."
        )

        if recommendations_df.empty:
            raise ValueError(
                "Recommendations dataframe is empty"
            )

        if FAIRNESS_ATTRIBUTE not in students_df.columns:
            raise ValueError(
                f"Missing fairness column: {FAIRNESS_ATTRIBUTE}"
            )

        if "student_id" not in recommendations_df.columns:
            raise ValueError(
                "student_id missing from recommendations"
            )

        merged = recommendations_df.merge(
            students_df[
                [
                    "student_id",
                    FAIRNESS_ATTRIBUTE
                ]
            ],
            on="student_id",
            how="left"
        )

        missing_count = (
            merged[FAIRNESS_ATTRIBUTE]
            .isna()
            .sum()
        )

        if missing_count > 0:
            logger.warning(
                f"{missing_count} records missing fairness attribute"
            )

        return merged

    except Exception as e:

        logger.exception(
            f"Attribute attachment failed: {e}"
        )

        raise


def calculate_group_statistics(
    df: pd.DataFrame,
    selection_threshold: float,
) -> dict:
    """
    Calculate fairness statistics
    for each protected group.
    """

    try:

        statistics = {}

        groups = (
            df[FAIRNESS_ATTRIBUTE]
            .dropna()
            .unique()
            .tolist()
        )

        for group in groups:

            group_df = df[
                df[FAIRNESS_ATTRIBUTE] == group
            ]

            total_records = len(group_df)

            qualified = group_df[
                group_df["match_score"] >= selection_threshold
            ]

            selected_count = len(qualified)

            selection_rate = (
                selected_count / total_records
                if total_records > 0
                else 0
            )

            statistics[group] = {

                "total_records": int(total_records),

                "selected_records": int(selected_count),

                "selection_rate": round(
                    selection_rate,
                    4
                ),

                "average_match_score": round(
                    float(group_df["match_score"].mean()),
                    2
                ),

                "minimum_match_score": round(
                    float(group_df["match_score"].min()),
                    2
                ),

                "maximum_match_score": round(
                    float(group_df["match_score"].max()),
                    2
                )
            }

        return statistics

    except Exception as e:

        logger.exception(
            f"Group statistics failed: {e}"
        )

        raise

def calculate_fairness_metrics(
    statistics: dict,
) -> dict:
    """
    Calculate disparate impact and parity gap.
    """

    try:

        rates = [
            value["selection_rate"]
            for value in statistics.values()
        ]

        if not rates:
            raise ValueError(
                "No selection rates available"
            )

        maximum_rate = max(rates)
        minimum_rate = min(rates)

        disparate_impact = (
            minimum_rate / maximum_rate
            if maximum_rate > 0
            else 0
        )

        parity_gap = (
            maximum_rate -
            minimum_rate
        )

        highest_group = max(
            statistics,
            key=lambda x: statistics[x]["selection_rate"]
        )

        lowest_group = min(
            statistics,
            key=lambda x: statistics[x]["selection_rate"]
        )

        return {

            "highest_selection_rate": round(
                maximum_rate,
                4
            ),

            "lowest_selection_rate": round(
                minimum_rate,
                4
            ),

            "highest_group": highest_group,

            "lowest_group": lowest_group,

            "average_selection_rate": round(
                sum(rates) / len(rates),
                4
            ),

            "disparate_impact": round(
                disparate_impact,
                4
            ),

            "parity_gap": round(
                parity_gap,
                4
            )
        }

    except Exception as e:

        logger.exception(
            f"Fairness metric calculation failed: {e}"
        )

        raise


def run_fairness_audit(
    recommendations_df: pd.DataFrame,
    students_df: pd.DataFrame,
) -> dict:
    """
    Execute complete fairness audit.
    """

    try:

        logger.info("=" * 60)
        logger.info("Running Fairness Audit")
        logger.info("=" * 60)

        logger.info(
            f"Selection threshold: {MATCH_SCORE_THRESHOLD}"
        )

        logger.info(
            f"Minimum Disparate Impact Required: {config.MIN_DISPARATE_IMPACT}"
        )

        if "match_score" not in recommendations_df.columns:
            raise ValueError(
                "match_score column required"
            )

        recommendations_df["match_score"] = pd.to_numeric(
            recommendations_df["match_score"],
            errors="coerce"
        )

        if recommendations_df["match_score"].isna().all():
            raise ValueError(
                "match_score contains no valid values"
            )

        audit_df = attach_attribute(
            recommendations_df,
            students_df
        )

        statistics = calculate_group_statistics(
            audit_df,
            MATCH_SCORE_THRESHOLD
        )

        if len(statistics) < 2:
            raise ValueError(
                "Minimum two groups required"
            )

        fairness_metrics = calculate_fairness_metrics(
            statistics
        )

        disparate_impact = (
            fairness_metrics["disparate_impact"]
        )

        fairness_status = (
            config.STATUS_PASS
            if disparate_impact >= config.MIN_DISPARATE_IMPACT
            else config.STATUS_FAIL
        )

        mitigation = (
            "Fairness requirements satisfied."
            if fairness_status == config.STATUS_PASS
            else (
                "Monitor domain imbalance and "
                "adjust ranking signals."
            )
        )

        report = {

            "fairness_attribute":
                FAIRNESS_ATTRIBUTE,

            "evaluation_method":
                "Match score threshold based selection",

            "match_score_threshold":
                MATCH_SCORE_THRESHOLD,

            "group_statistics":
                statistics,

            "fairness_metrics":
                fairness_metrics,

            "minimum_required":
                config.MIN_DISPARATE_IMPACT,

            "fairness_status":
                fairness_status,

            "mitigation_action":
                mitigation
        }

        with open(
            config.FAIRNESS_REPORT_FILE,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                report,
                file,
                indent=4
            )

        logger.info("Fairness Report:")

        for group, values in statistics.items():

            logger.info(
                f"{group:<18} "
                f"Count={values['total_records']:<6} "
                f"Selected={values['selected_records']:<6} "
                f"Rate={values['selection_rate']:.4f} "
                f"AvgScore={values['average_match_score']:.2f}"
            )

        logger.info(
            f"Highest Selection Rate : "
            f"{fairness_metrics['highest_selection_rate']}"
        )

        logger.info(
            f"Lowest Selection Rate  : "
            f"{fairness_metrics['lowest_selection_rate']}"
        )

        logger.info(
            f"Disparate Impact       : "
            f"{fairness_metrics['disparate_impact']}"
        )

        logger.info(
            f"Parity Gap             : "
            f"{fairness_metrics['parity_gap']}"
        )

        logger.info(
            f"Fairness Status        : "
            f"{fairness_status}"
        )

        return report

    except Exception as e:

        logger.exception(
            f"Fairness audit failed: {e}"
        )

        raise